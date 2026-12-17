#!/usr/bin/env python3
"""Validate PINCHCO Case 23 transcription, per-stream heat duty, energy balance and network results."""
from __future__ import annotations
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "datasets" / "PINCHCO-Case-23-Bandar-Imam"

def load(relative: str) -> list[dict[str, str]]:
    with (DATA / relative).open('r', encoding='utf-8-sig', newline='') as handle:
        return list(csv.DictReader(handle))

def num(row: dict[str, str], key: str) -> float:
    value = row.get(key, '')
    return float(value) if value not in (None, '') else 0.0

def close(actual: float, expected: float, tolerance: float, label: str) -> None:
    if abs(actual - expected) > tolerance:
        raise AssertionError(f'{label}: got {actual:.8f}; expected {expected:.8f}; tolerance {tolerance}')

def main() -> int:
    streams = load('processed/streams.csv')
    utilities = load('processed/utilities.csv')
    reconciliation = load('validation/stream-duty-reconciliation.csv')
    networks = load('processed/network-results.csv')
    assert len(streams) == 16
    assert sum(r['stream_type'] == 'hot' for r in streams) == 6
    assert sum(r['stream_type'] == 'cold' for r in streams) == 10
    assert len(utilities) == 3
    assert len(reconciliation) == 16
    hot_sum = cold_sum = max_abs = 0.0
    for row in streams:
        dt = abs(num(row, 'target_temperature_C') - num(row, 'supply_temperature_C'))
        calculated = num(row, 'heat_capacity_flowrate_kW_K') * dt
        residual = calculated - num(row, 'heat_duty_kW')
        max_abs = max(max_abs, abs(residual))
        if row['stream_type'] == 'hot': hot_sum += num(row, 'heat_duty_kW')
        else: cold_sum += num(row, 'heat_duty_kW')
    status = {r['stream_id']: r['assessment'] for r in reconciliation}
    assert sum(v == 'PASS_WITH_ROUNDING' for v in status.values()) == 13
    assert sum(v == 'MINOR_SOURCE_MISMATCH' for v in status.values()) == 2
    assert status.get('C10') == 'MAJOR_SOURCE_MISMATCH'
    close(max_abs, 599.30, 0.01, 'Maximum absolute stream-duty residual (kW)')
    utility = {r['utility_id']: r for r in utilities}
    heat = num(utility['Flue gas'], 'heat_duty_kW')
    steam = num(utility['Steam'], 'heat_duty_kW')
    cooling = num(utility['Cooling water'], 'heat_duty_kW')
    balance = hot_sum + heat + steam - cold_sum - cooling
    close(balance, 0.0, 0.01, 'Aggregate process/utility energy-balance residual (kW)')
    utility_cost = sum(num(r, 'heat_duty_kW') * num(r, 'unit_cost_USD_per_kW_year') for r in utilities) / 1000.0
    close(utility_cost, 1170.25209, 0.0001, 'Calculated annual utility cost (kUSD/year)')
    assert len(networks) == 30
    table23_3 = [r for r in networks if r['source_table_or_figure'] == 'Table 23.3']
    figure23 = [r for r in networks if r['source_table_or_figure'].startswith('Figure 23.') ]
    table23_4 = [r for r in networks if r['source_table_or_figure'] == 'Table 23.4']
    assert len(table23_3) == 8 and len(figure23) == 9 and len(table23_4) == 12
    for row in networks:
        if row.get('energy_cost_kUSD_per_year') and row.get('capital_cost_kUSD_per_year') and row.get('total_cost_kUSD_per_year'):
            close(num(row, 'energy_cost_kUSD_per_year') + num(row, 'capital_cost_kUSD_per_year'), num(row, 'total_cost_kUSD_per_year'), 0.02, row['record_id'] + ' cost components')
    table_base = next(r for r in table23_3 if r['record_id'] == 'C23-T23.3-ONE-3')
    fig_base = next(r for r in figure23 if r['record_id'] == 'C23-F233-NETWORK')
    assert num(table_base, 'heating_load_value') == 8717
    assert num(fig_base, 'heating_load_value') == 8714
    assert num(table_base, 'total_cost_kUSD_per_year') == 6657.97
    assert num(fig_base, 'total_cost_kUSD_per_year') == 6663.17
    print('PASS: 16 process streams (6 hot, 10 cold), 3 utilities.')
    print('PASS: 13 rounding-compatible rows; C4/C8 minor discrepancies; C10 major discrepancy retained.')
    print(f'PASS: max absolute row residual = {max_abs:.2f} kW; aggregate energy balance = {balance:.2f} kW.')
    print(f'PASS: annual utility arithmetic = {utility_cost:.5f} kUSD/y; source Table 23.2 rounded to 1,170.')
    print('PASS: 30 result records; Figure 23.3/Table 23.3 conflict preserved and asserted.')
    print('LIMIT: no independent HEN synthesis, no raw historian, no fouling or global-optimality claim.')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
