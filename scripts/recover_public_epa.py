#!/usr/bin/env python3
from pathlib import Path
import hashlib, requests, time
OUT=Path("/tmp/epa-recovery"); OUT.mkdir(parents=True,exist_ok=True)
S=requests.Session(); S.headers.update({"User-Agent":"RefineryHeatIntegrationResearch/1.0"})
SOURCES=[
("component2-all-pollutants.accdb","https://www.epa.gov/sites/default/files/2016-07/petrefactualemissionshapcapotherthru20140131.accdb",True),
("component2-hap-only.accdb","https://www.epa.gov/sites/default/files/2016-07/petrefactualemissionshaponlythru20140131.accdb",True),
("component3-summary.xlsx","https://downloads.regulations.gov/EPA-HQ-OAR-2010-0682-0078/content.xlsx",False),
("component4-fcc-summary.xlsx","https://downloads.regulations.gov/EPA-HQ-OAR-2010-0682-0086/content.xlsx",False),
("component4-delayed-coker-summary.xlsx","https://downloads.regulations.gov/EPA-HQ-OAR-2010-0682-0085/content.xlsx",False),
("component4-catalytic-reformer-summary.xlsx","https://downloads.regulations.gov/EPA-HQ-OAR-2010-0682-0084/content.xlsx",False),
("component4-hydrogen-plant-summary.xlsx","https://downloads.regulations.gov/EPA-HQ-OAR-2010-0682-0079/content.xlsx",False),
("component4-sulfur-recovery-summary.xlsx","https://downloads.regulations.gov/EPA-HQ-OAR-2010-0682-0080/content.xlsx",False),
("component4-cooling-water-summary.xlsx","https://downloads.regulations.gov/EPA-HQ-OAR-2010-0682-0083/content.xlsx",False),
("component4-fuel-gas-summary.xlsx","https://downloads.regulations.gov/EPA-HQ-OAR-2010-0682-0081/content.xlsx",False),
("component4-wastewater-summary.xlsx","https://downloads.regulations.gov/EPA-HQ-OAR-2010-0682-0082/content.xlsx",False),
("refx-phd-thesis.pdf","https://files.core.ac.uk/download/511316852.pdf",False),
("eu28-industrial-process-waste-heat.xlsx","https://data.mendeley.com/public-files/datasets/gyxjmvzbx8/files/f0125906-8741-472c-87be-d39d749b845c/file_downloaded?download=1",False)]
lines=["# EPA public-file recovery attempt","","HTTP results from the GitHub Actions runner. Only signature-validated original XLSX/PDF/ACCDB responses count as downloads.",""]
csv=["filename,status,url,http_status,bytes,sha256,content_type,notes"]
for name,url,large in SOURCES:
 status="failed"; code=""; size=0; digest=""; ctype=""; note=""
 try:
  with S.get(url,stream=True,timeout=(30,180),allow_redirects=True) as r:
   code=r.status_code; ctype=r.headers.get("Content-Type","")
   if code!=200: note=f"HTTP {code}"
   else:
    tmp=OUT/(name+".part"); h=hashlib.sha256(); size=0
    with tmp.open("wb") as f:
     for chunk in r.iter_content(1024*1024):
      if chunk: f.write(chunk); h.update(chunk); size+=len(chunk)
    with tmp.open("rb") as fh: head=fh.read(16)
    valid = head.startswith(b"PK") if name.endswith(".xlsx") else head.startswith(b"%PDF-") if name.endswith(".pdf") else head.startswith(bytes.fromhex("d0cf11e0a1b11ae1"))
    if not valid: note="HTTP 200 but file signature is not expected XLSX/PDF/ACCDB; discarded"; tmp.unlink(missing_ok=True)
    else:
     digest=h.hexdigest(); target=OUT/(name+".large" if large and size>90_000_000 else name); tmp.replace(target); status="downloaded"; note="Original bytes preserved"
 except Exception as e: note=f"{type(e).__name__}: {e}"
 csv.append(",".join([name,status,url,str(code),str(size),digest,ctype.replace(",",";"),note.replace(",",";")]))
 lines.append(f"- **{name}**: {status}; HTTP {code or 'no response'}; {size:,} bytes; SHA256 {digest or 'n/a'}. {note}")
 time.sleep(1)
(OUT/"manifest.csv").write_text("\n".join(csv)+"\n",encoding="utf-8")
lines += ["","Only valid original XLSX/PDF/ACCDB files are accepted. Large ACCDB files are staged for a GitHub Release, not committed as ordinary Git blobs."]
Path("datasets/RECOVERY-ATTEMPT-REPORT.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
print("\n".join(lines))
