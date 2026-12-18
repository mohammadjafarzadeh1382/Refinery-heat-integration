import csv, json
from pathlib import Path
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import lil_matrix

ROOT=Path(__file__).resolve().parents[1]
INPUT=ROOT/'results/hen-screening/EXP-18-PINCH-SEGMENTATION-2026-12-18.csv'
OUT=ROOT/'results/hen-screening'
TOL=1e-8

def load_segments(path):
    rows=list(csv.DictReader(path.open()))
    segs=[]
    for r in rows:
        cp=float(r['CP_kW_per_K']); lo=float(r['shifted_low_C']); hi=float(r['shifted_high_C']); p=float(r['pinch_shifted_C'])
        for zone,a,b in [('above',max(lo,p),hi),('below',lo,min(hi,p))]:
            if b-a>TOL:
                segs.append(dict(case_id=r['case_id'],stream_id=r['stream_id'],segment_id=f"{r['stream_id']}:{zone}",role=r['role'],zone=zone,cp=cp,low=a,high=b))
    return segs

def solve_case(segs,case,dtmin,stages=3,time_limit=60):
    ss=[s for s in segs if s['case_id']==case]
    edges=[]
    for h in [x for x in ss if x['role']=='hot']:
      for c in [x for x in ss if x['role']=='cold' and x['zone']==h['zone']]:
        head=h['high']-c['low']
        if head>TOL:
          qmax=min(h['cp']*(h['high']-h['low']),c['cp']*(c['high']-c['low']),h['cp']*head,c['cp']*head)
          if qmax>TOL: edges.append(dict(h=h,c=c,head=head,qmax=qmax))
    ns=len(ss); ne=len(edges); S=stages
    nT=ns*(S+1); nQ=ne*S; nY=ne*S; nv=nT+nQ+nY
    def it(i,t): return i*(S+1)+t
    def iq(e,t): return nT+e*S+t
    def iy(e,t): return nT+nQ+e*S+t
    lb=np.full(nv,-np.inf); ub=np.full(nv,np.inf); integ=np.zeros(nv,dtype=int)
    for i,s in enumerate(ss):
      for t in range(S+1): lb[it(i,t)]=s['low']; ub[it(i,t)]=s['high']
    for e,x in enumerate(edges):
      for t in range(S):
        ub[iq(e,t)]=x['qmax']; lb[iq(e,t)]=0
        lb[iy(e,t)]=0; ub[iy(e,t)]=1; integ[iy(e,t)]=1
    rows=[]; lows=[]; highs=[]
    def add(coefs,lo=-np.inf,hi=np.inf):
      rows.append(coefs); lows.append(lo); highs.append(hi)
    idx={s['segment_id']:i for i,s in enumerate(ss)}
    for i,s in enumerate(ss):
      initial=s['high'] if s['role']=='hot' else s['low']
      add({it(i,0):1},initial,initial)
      for t in range(S):
        co={it(i,t+1):1,it(i,t):-1}
        for e,x in enumerate(edges):
          if x['h'] is s: co[iq(e,t)]=1/s['cp']
          elif x['c'] is s: co[iq(e,t)]=-1/s['cp']
        add(co,0,0)
        co={}
        for e,x in enumerate(edges):
          if x['h'] is s or x['c'] is s: co[iy(e,t)]=1
        if co: add(co,hi=1)
    for e,x in enumerate(edges):
      hi=idx[x['h']['segment_id']]; ci=idx[x['c']['segment_id']]
      M=max(x['c']['high']-x['h']['low'],x['h']['high']-x['c']['low'],1.0)+1.0
      for t in range(S):
        add({iq(e,t):1,iy(e,t):-x['qmax']},hi=0)
        add({it(hi,t):1,it(ci,t+1):-1,iy(e,t):-M},lo=-M)
        add({it(hi,t+1):1,it(ci,t):-1,iy(e,t):-M},lo=-M)
    for i,s in enumerate(ss):
      mandatory=(s['zone']=='above' and s['role']=='hot') or (s['zone']=='below' and s['role']=='cold')
      if mandatory:
        target=s['low'] if s['role']=='hot' else s['high']
        add({it(i,S):1},target,target)
    A=lil_matrix((len(rows),nv),dtype=float)
    for r,co in enumerate(rows):
      for j,v in co.items(): A[r,j]=v
    res=milp(np.zeros(nv),integrality=integ,bounds=Bounds(lb,ub),
      constraints=LinearConstraint(A.tocsr(),np.array(lows),np.array(highs)),
      options={'time_limit':time_limit,'mip_rel_gap':0.0})
    status='FEASIBLE_STAGED_RESTRICTED_SUPERSTRUCTURE' if res.success else ('INFEASIBLE_STAGED_RESTRICTED_SUPERSTRUCTURE' if res.status==2 else 'NOT_SOLVED')
    out=dict(case_id=case,stages=S,dtmin_C=dtmin,candidate_edges=ne,status=status,
      solver_message=str(res.message),solver='SciPy milp / HiGHS',active_matches=[],stream_balances=[])
    if not res.success: return out
    xvec=res.x; active=[]
    for e,x in enumerate(edges):
      for t in range(S):
        q=float(xvec[iq(e,t)]); y=round(xvec[iy(e,t)])
        if y and q>TOL:
          hi=idx[x['h']['segment_id']]; ci=idx[x['c']['segment_id']]
          hin=xvec[it(hi,t)]; hout=xvec[it(hi,t+1)]; cin=xvec[it(ci,t)]; cout=xvec[it(ci,t+1)]
          active.append(dict(stage=t+1,zone=x['h']['zone'],hot_stream_id=x['h']['stream_id'],
            cold_stream_id=x['c']['stream_id'],duty_kW=q,hot_in_shifted_C=hin,
            hot_out_shifted_C=hout,cold_in_shifted_C=cin,cold_out_shifted_C=cout,
            hot_in_cold_out_shifted_gap_C=hin-cout,hot_out_cold_in_shifted_gap_C=hout-cin))
    for i,s in enumerate(ss):
      ti=xvec[it(i,0)]; tf=xvec[it(i,S)]
      total=(ti-tf)*s['cp'] if s['role']=='hot' else (tf-ti)*s['cp']
      residual=s['cp']*(s['high']-s['low'])-total
      out['stream_balances'].append(dict(segment_id=s['segment_id'],role=s['role'],zone=s['zone'],
        initial_shifted_C=ti,final_shifted_C=tf,allocated_process_duty_kW=total,
        unallocated_segment_duty_kW=residual))
    out['active_matches']=active
    out['active_exchanger_stage_assignments']=len(active)
    out['total_process_heat_recovery_kW']=sum(x['duty_kW'] for x in active)
    out['minimum_hot_utility_above_pinch_kW']=sum(x['unallocated_segment_duty_kW'] for x in out['stream_balances'] if x['zone']=='above' and x['role']=='cold')
    out['minimum_cold_utility_below_pinch_kW']=sum(x['unallocated_segment_duty_kW'] for x in out['stream_balances'] if x['zone']=='below' and x['role']=='hot')
    out['max_terminal_gap_violation_C']=max([max(0,-x['hot_in_cold_out_shifted_gap_C'],-x['hot_out_cold_in_shifted_gap_C']) for x in active] or [0])
    out['max_mandatory_terminal_residual_kW']=max([abs(x['unallocated_segment_duty_kW']) for x in out['stream_balances'] if ((x['zone']=='above' and x['role']=='hot') or (x['zone']=='below' and x['role']=='cold'))] or [0])
    if out['max_terminal_gap_violation_C']>1e-7 or out['max_mandatory_terminal_residual_kW']>1e-5:
      raise RuntimeError('EXP-21B post-solve terminal or mandatory-duty validation failed')
    return out

def write_outputs(results,outdir):
  outdir.mkdir(parents=True,exist_ok=True)
  summary=[]; matches=[]; balances=[]
  for r in results:
    summary.append({k:v for k,v in r.items() if k not in ('active_matches','stream_balances')})
    matches.extend(r['active_matches']); balances.extend(r['stream_balances'])
  def write(path,rows):
    if not rows: path.write_text('',encoding='utf-8'); return
    fields=list(dict.fromkeys(k for row in rows for k in row))
    with path.open('w',encoding='utf-8',newline='') as f:
      w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); w.writeheader()
      for row in rows:
        w.writerow({k:(format(v,'.12g') if isinstance(v,(float,np.floating)) else v) for k,v in row.items()})
  write(outdir/'EXP-21B-STAGED-SUPERSTRUCTURE-SUMMARY-2026-12-18.csv',summary)
  write(outdir/'EXP-21B-STAGED-SUPERSTRUCTURE-MATCHES-2026-12-18.csv',matches)
  write(outdir/'EXP-21B-STAGED-SUPERSTRUCTURE-STREAM-BALANCES-2026-12-18.csv',balances)
  payload={'experiment_id':'EXP-21B','method':'mixed-integer linear feasibility model for fixed-CP serial staged exchangers; no stream splitting',
    'coordinate_note':'EXP-18 shifted-temperature coordinates are used; nonnegative shifted terminal gaps are equivalent to actual terminal approaches meeting ΔTmin.',
    'assumptions':['constant CP','sensible heat only','counter-current exchangers','no stream splitting or mixing',
      'at most one exchanger per stream segment per stage','a stream segment may pass through multiple exchangers in sequence',
      'same-pinch-zone matches only','no area, pressure drop, hydraulics, controllability, fouling or economics'],'cases':summary}
  (outdir/'EXP-21B-STAGED-SUPERSTRUCTURE-2026-12-18.json').write_text(
    json.dumps(payload,indent=2,ensure_ascii=False,allow_nan=False)+'\n',encoding='utf-8')

if __name__=='__main__':
  segs=load_segments(INPUT)
  results=[solve_case(segs,'ZAWIA_REFORMER_2026',25,3),solve_case(segs,'ZAWIYA_CDU_2026',20,3)]
  write_outputs(results,OUT)
  print(json.dumps([{'case_id':r['case_id'],'status':r['status'],'candidate_edges':r['candidate_edges'],
    'active_assignments':r.get('active_exchanger_stage_assignments'),
    'process_heat_recovery_kW':r.get('total_process_heat_recovery_kW')} for r in results],indent=2))
