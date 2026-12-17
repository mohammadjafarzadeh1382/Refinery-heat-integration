#!/usr/bin/env python3
"""Validate PINCHCO Case 24 stream arithmetic, energy balance and benchmark costs."""
from __future__ import annotations
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'datasets' / 'PINCHCO-Case-24-Crude-Fractionation'
def load(name: str) -> list[dict[str, str]]:
    with (DATA / name).open('r', encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))
def number(row: dict[str, str], key: str) -> float:
    value = row.get(key, '')
    return float(value) if value not in (None, '') else 0.0
def close(a: float, b: float, tol: float, label: str) -> None:
    if abs(a - b) > tol:
        raise AssertionError(f'{label}: {a} differs from {b} by more than {tol}')

def main() -> int:
    streams = load('processed/streams.csv')
    utilities = load('processed/utilities.csv')
    results = load('processed/network-results.csv')
    bands = load('processed/reduced-grid-bands.csv')
    assert len(streams) == 13, f'Expected 13 process streams, got {len(streams)}'
    assert sum(r['stream_type'] == 'hot' for r in streams) == 11
    assert sum(r['stream_type'] == 'cold' for r in streams) == 2
    assert len(utilities) == 2, f'Expected 2 utilities, got {len(utilities)}'
    max_abs = 0.0
    hot_sum = 0.0
    cold_sum = 0.0
    for r in streams:
        ts = number(r, 'supply_temperature_C')
        tt = number(r, 'target_temperature_C')
        dt = ts - tt if r['stream_type'] == 'hot' else tt - ts
        q_calc = number(r, 'heat_capacity_flowrate_kW_K') * dt
        residual = q_calc - number(r, 'heat_duty_kW')
        max_abs = max(max_abs, abs(residual))
        if r['stream_type'] == 'hot':
            hot_sum += number(r, 'heat_duty_kW')
        else:
            cold_sum += number(r, 'heat_duty_kW')
    if max_abs > 0.1:
        raise AssertionError(f'Maximum stream duty residual {max_abs:.5f} kW > 0.1 kW')
    u = {r['utility_id'].lower(): r for r in utilities}
    heat = number(u['heating'], 'heat_duty_kW')
    cool = number(u['cooling'], 'heat_duty_kW')
    balance = cold_sum - hot_sum - heat + cool
    close(balance, 0.0, 0.1, 'Aggregate process/utility energy-balance residual (kW)')
    utility_cost = sum(number(r, 'heat_duty_kW') * number(r, 'unit_cost_USD_per_kW_year') for r in utilities) / 1000.0
    close(utility_cost, 2123.44, 0.02, 'Table 24.2 annual utility cost (kUSD/y)')
    area_cost = (12943.94 * 55.0 + 18 * 25000.0) / 1000.0
    close(area_cost, 1161.92, 0.02, 'Table 24.2 annual investment/area cost (kUSD/y)')
    close(utility_cost + area_cost, 3285.36, 0.03, 'Table 24.2 total annual cost (kUSD/y)')
    table23 = [r for r in results if r['source_table_or_figure'] == 'Table 24.3']
    assert len(table23) == 18, f'Expected 18 Table 24.3 result rows, got {len(table23)}'
    for r in table23:
        total = number(r, 'utility_cost_kUSD_per_y') + number(r, 'area_cost_kUSD_per_y')
        close(total, number(r, 'total_cost_kUSD_per_y'), 0.02, f"{r['record_id']} cost components")
    for group in ('NO_EMAT', 'EMAT_10_C'):
        group_rows = [r for r in table23 if r['scenario_group'] == group]
        own = [r for r in group_rows if r['source_label'].startswith('This research;')]
        best = min(number(r, 'total_cost_kUSD_per_y') for r in own)
        for r in group_rows:
            delta = (number(r, 'total_cost_kUSD_per_y') - best) / best * 100.0
            close(delta, number(r, 'source_cost_delta_percent'), 0.015, f"{r['record_id']} cost delta")
    assert len(bands) == 15, f'Expected 15 Table 24.4 reduced-grid rows, got {len(bands)}'
    expected_band_names = {
        'Heating', 'VR1', 'VR2', 'LCR', 'SR-Quench', 'HVGO', 'LGO', 'HGO',
        'MCR', 'Kerosene', 'TCR', 'LVGO', 'Crude 1', 'Crude 2', 'Cooling',
    }
    assert {r['stream_id_or_utility'] for r in bands} == expected_band_names
    assert len(results) == 23, f'Expected 23 network/result records, got {len(results)}'
    print('PASS: 13 process stream duties; 11 hot/2 cold; 2 utilities.')
    print(f'PASS: max stream-duty residual = {max_abs:.5f} kW; aggregate energy balance = {balance:.5f} kW.')
    print(f'PASS: utility cost = {utility_cost:.4f}; area cost = {area_cost:.4f}; TAC = {utility_cost + area_cost:.4f} kUSD/y.')
    print('PASS: 18 Table 24.3 cost rows; 15 Table 24.4 band rows; 23 result records.')
    print('LIMIT: this validates transcriptions and arithmetic, not independent HEN synthesis or global optimality.')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
