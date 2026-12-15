# IndustryForge — data dictionary

Column-by-column reference for the deposited IndustryForge artefacts. It is
generated to describe, and kept in sync with (see
`industryforge/tests/test_data_dictionary.py`), the canonical build

    results/dataset/2023_20260815-0517/   (base year 2023, EU-30, 4 645 plant rows)

A *version directory* is written once and never mutated; a downstream consumer
pins the version string and is guaranteed byte-stable inputs. Every Parquet file
is self-describing: its `industryforge.units` file-metadata key carries the
column→unit map documented here, `industryforge.artifact` names the schema, and
`industryforge.meta` carries `{"version", "year"}`.

## Conventions used throughout

- **Country codes** are ISO-2 with the Eurostat spellings `GR` (not `EL`) and
  `UK` (not `GB`).
- **Coordinates** `lat`/`lon` are decimal degrees on **EPSG:4326 (WGS 84)**.
  (Geodata elsewhere in the wider project uses EPSG:2154; the deposited dataset
  does **not** — it ships lon/lat degrees.)
- **Energy** is MWh/yr (or GWh/yr where a column name says `_gwh`); **mass /
  production** is t/yr; **CO₂** is t CO₂/yr; **year** is a calendar year.
- **Type** is the declared dtype family (`str` | `float` | `int`); on disk
  `str` is Arrow `string`, `float` is `float64`, `int` is `int64`.
- **Missing is not zero.** A physical quantity written as NA means *not
  observed / not applicable*, never "measured to be zero". The clearest case is
  `co2_biogenic_t`: it is NA when the operator did not file *both* E-PRTR labels
  (total and excl-biomass), and is only 0 when both were filed and the biogenic
  slice genuinely came out at zero.
- **Two accounting layers, deliberately distinct.** The plant master
  (`industry/facilities.parquet`) carries *bottom-up, pre-anchoring recipe*
  energy on the process-sector taxonomy (steel, glass, refinery…). The carrier
  files (`carriers/*.parquet`) are the *anchored, energy-complete* layer: they
  re-bucket onto the Eurostat/JRC-IDEES branch taxonomy (iron & steel,
  non-metallic minerals, chemical & petrochemical…) and reconcile to the
  national branch total. The master is **not** constrained to sum to the
  anchored carrier totals, and the two differ by carrier and in sign. Every
  national or EU-wide carrier total in the paper refers to the *anchored carrier
  layer*, never to the master demand columns.
- **The provenance string is frozen.** `production_source` (master) and
  `provenance` (carrier layer) are human-readable *renderings*; no module may
  parse them. The typed provenance columns are the structured source of truth.
- **Do not add useful heat or hydrogen to the fuels.** `heat` is *useful process
  heat*, produced from the `methane`, `coal`, `oil` and `biomass` listed beside
  it, and the `hydrogen` this dataset carries is made from the `methane` already
  counted: both are reported with `accounting_basis = useful` and belong
  *beside* a total, never inside one. The carriers a total may add are
  `industryforge.constants.SUMMABLE_CARRIERS` (the nine minus those two). The
  same holds within a plant row: `heat_demand_mwh_per_yr` is never added to the
  fuel columns, and the four `process_heat_*_mwh` bands plus
  `electricity_direct_mwh` are a *re-split* of those same fuels, not an
  addition to them.
- **Do not add across accounting bases without saying so.** `delivered`,
  `useful`, `non_energy` (feedstock), `reductant` and `own_use` answer different
  questions; a Eurostat- or JRC-comparable final-energy figure is the
  `delivered` slice, not the column total.
- **Do not add the two CO₂ decompositions together.** `co2_process_t +
  co2_combustion_t == verified`, **and** `co2_process_t + co2_vector_implied_t +
  co2_feedstock_implied_t + co2_gas_export_credit_t + co2_other_t == verified`
  are two *alternative* splits of the same figure. Adding all of them
  double-counts. Likewise the molecule columns
  (`production_{ethylene,propylene,butadiene}_t_per_yr`) are an *allocation* of
  `production_t_per_yr` and sum to it — they must not be added to it.

---

<!-- artifact: industry_facilities -->
## `industry/facilities.parquet` — the plant master

One row per plant–product. 82 columns, 4 645 rows in the canonical build,
spanning 30 countries, 31 sectors and 300 NUTS-2 regions. Columns are grouped by
theme below; every column of the file appears in exactly one group table.

### Identity and location

| Column | Type | Unit | Nullability & NA meaning | Domain / notes |
|---|---|---|---|---|
| `facility_id` | str | — | non-null | Stable plant identifier (unique per row in this build). |
| `name` | str | — | NA = operator/site name unknown | Free text. |
| `country` | str | — | non-null | ISO-2 (`GR`/`UK` convention); 30 EU-30 codes. |
| `nuts2_id` | str | — | non-null | NUTS-2 region code from point-in-polygon assignment. |
| `lat` | float | deg | NA = no located coordinates | EPSG:4326 latitude. |
| `lon` | float | deg | NA = no located coordinates | EPSG:4326 longitude. |
| `address` | str | — | NA = no postal address | Free text. |
| `coord_source` | str | — | NA where `lat`/`lon` are NA | Register that supplied the surviving coordinates: `eutl_register`, `climate_trace`, `hotmaps`, `uk_ets`, `cgfi_paper`, `cgfi_ethylene`, `chem_derivatives`, `gem`, `gem_v2`, `concawe_refineries`, `methanol_europe`, `aluminium_europe`, `supplementary`, `gazetteer`. |
| `coord_confidence` | str | — | non-null | `high` (precise asset coordinate) / `low` (imputed or coarse). |

### Classification

| Column | Type | Unit | Nullability & NA meaning | Domain / notes |
|---|---|---|---|---|
| `sector` | str | — | non-null | One of the 31 sited sectors (e.g. `steel`, `cement`, `paper`, `refinery`, `olefins`, `aluminum`). |
| `nace_code` | str | — | NA = no NACE assigned | NACE Rev.2 activity code. |
| `product` | str | — | non-null | Human-readable product label, one per sector (e.g. `crude steel`, `cement clinker`). |
| `process` | str | — | NA = no resolved process | Resolved production process/technology (free-ish token, e.g. `bf_bof`, `membrane`, `float`). |
| `route` | str | — | NA = no canonical route | Canonical route token: `bf_bof`, `scrap_eaf`, `dri_eaf`, `eaf`, `integrated`, `grinding`, `kraft`, `mechanical`, `recycled`, `naphtha`, `ethane`, `smr`, `refinery`, `float`, `lime`, `shaft`, `rotary`, `wet`, `semidry`, `lowtsr`, `hightsr`, `primary`, `secondary`, `alumina`. |
| `primary_secondary` | str | — | NA = not applicable to sector | `primary` (ore/virgin) / `secondary` (scrap/recycled). |

### Physical levels

| Column | Type | Unit | Nullability & NA meaning | Domain / notes |
|---|---|---|---|---|
| `production_t_per_yr` | float | t/yr | NA = no production quantity established | Product output for the base year. |
| `capacity_t_per_yr` | float | t/yr | NA = no register capacity | Nameplate capacity. |
| `production_ethylene_t_per_yr` | float | t/yr | NA = not a steam-cracker row | Allocation of `production_t_per_yr` (PRODCOM mass shares). Sums to it; do not add. |
| `production_propylene_t_per_yr` | float | t/yr | NA = not a steam-cracker row | Allocation of `production_t_per_yr`. Do not add. |
| `production_butadiene_t_per_yr` | float | t/yr | NA = not a steam-cracker row | Allocation of `production_t_per_yr`. Do not add. |

### Provenance (typed) — the structured twin of `production_source`

`production_source` is the frozen rendered string. The typed columns below are
the source of truth (see `industryforge/provenance.py`). Source tags used in the
`*_feed`/`merge_sources` columns are register names: `eutl_register`, `uk_ets`,
`climate_trace`, `hotmaps`, `gem`, `gem_v2`, `cgfi_paper`, `cgfi_ethylene`,
`petchem_europe`, `eurochlor`, `lma_aluminium`, `aluminium_europe`,
`concawe_refineries`, `methanol_europe`, `chem_derivatives`, `supplementary`,
`gazetteer`.

| Column | Type | Unit | Nullability & NA meaning | Domain / notes |
|---|---|---|---|---|
| `production_source` | str | — | NA possible where empty | **Frozen** human-readable provenance rendering. Do not parse. |
| `merge_sources` | str | — | non-null (`""` = never merged) | `+`-joined source tags this row was composed from. |
| `id_feed` | str | — | non-null (`""` = absent) | Source that supplied the facility identity. |
| `capacity_feed` | str | — | non-null (`""` = absent) | Source behind the capacity figure (first `cap:` token; later merge notes do not change it). |
| `emissions_feed` | str | — | non-null (`""` = absent) | Source behind the emissions figure (first `emis:` token). |
| `coord_feed` | str | — | non-null (`""` = absent) | Source behind the surviving coordinates. |
| `production_derivation` | str | — | non-null (default `none`) | How the current `production_t_per_yr` was obtained, last-write-wins. Closed set: `source_reported` / `from_emissions` / `from_capacity` / `national_reconciled` / `none`. |
| `subprocess_method` | str | — | non-null (`""` = none) | Raw route/sub-process token (`method=`), e.g. `kraft`, `recycled`, `lowtsr`, `bf_bof`, `membrane`. |
| `subprocess_method_source` | str | — | non-null | Write-time grade of the sub-process token: `real` (per-plant/activity source) / `share_estimate` (published share default) / `none` (bare sector key). |
| `merge_events` | str | — | non-null (`""` = no post-composition events) | `+`-joined, ordered audit trail. Closed vocabulary (see appendix): `emis_from_production`, `prod_from_emis`, `coords_nulled`, `coords_outermost_region`, `pool_transfer`, `asset_merged`, `doublon_crosswalk`, `plant_identity`, `site_override`, `sector_by_activity_default`, `processing_site`, `verified_swap`, `prod_capacity_est`, `emissions_consistent`, `prod_capacity_cf`, `nulled_phantom`, `capped_to_emissions`, `capped_to_capacity`, `verified_dup_dropped`, `seeded_from_verified_co2`, `reconciled_reported`, `reconciled_residual`, `ct_pool_prod_nulled`. |
| `member_ids` | str | — | NA = one source row | Every source row id merged into this plant, `+`-joined, from the site clustering, the asset-register merge and the curated plant identities (`data/plant_identity.csv`). Only an installation curated into the plant binds its verified CO2 to this row by id; the register's own merges are an audit trail, not an identity. |

### Raw emissions feeds

| Column | Type | Unit | Nullability & NA meaning | Domain / notes |
|---|---|---|---|---|
| `ct_emissions_t_co2` | float | tCO2/yr | NA = no Climate TRACE match | Climate TRACE modelled CO₂ (enrichment only; known to over-state large steel/cement). |
| `verified_emissions_t_co2` | float | tCO2/yr | NA = not an ETS/UK-ETS installation | Third-party **verified** CO₂ from the EU-ETS / UK-ETS registry. |
| `reported_emissions_t_co2` | float | tCO2/yr | NA = no E-PRTR match | Operator-reported CO₂ (E-PRTR). |

### CO₂ crosswalk and decomposition

`verified = process + combustion`, and separately `verified = process +
vector-implied + feedstock-implied + gas-export-credit + other`. Two alternative
splits — never add all of them.

| Column | Type | Unit | Nullability & NA meaning | Domain / notes |
|---|---|---|---|---|
| `eprtrID` | str | — | NA = no crosswalk | E-PRTR facility identifier (EUTL→E-PRTR crosswalk). |
| `eprtr_co2_t` | float | tCO2/yr | NA = no E-PRTR CO₂-to-air | E-PRTR CO₂-to-air (total label). |
| `co2_verified_t` | float | tCO2/yr | NA = not natively verified | Verified figure carried into the decomposition; equals `verified_emissions_t_co2` where the plant is natively verified. |
| `co2_process_t` | float | tCO2/yr | NA = no benchmark or no production | Fatal/process CO₂ (production × cited product benchmark β). |
| `co2_combustion_t` | float | tCO2/yr | NA = not verified | Combustion CO₂ = `co2_verified_t − co2_process_t` (the fuel-calibration input). |
| `co2_biogenic_t` | float | tCO2/yr | **NA = the two E-PRTR labels were not both filed** (missing-not-zero); 0 only when both filed and biogenic is genuinely zero | Biogenic CO₂ = max(E-PRTR total − ETS, 0). |
| `co2_basis` | str | — | non-null | How the process/combustion split was obtained: `process_benchmark` / `no_process_benchmark` / `no_production` / `no_reported_co2` / `co2_only_lime_calcination_split`. `benchmark_exceeds_verified` is declared in code but not written in this build. |
| `co2_vector_implied_t` | float | tCO2/yr | NA = no fossil combustion vector | CO₂ implied by the plant's fossil combustion vectors. |
| `co2_feedstock_implied_t` | float | tCO2/yr | NA = no oxidised feedstock (most rows) | CO₂ from the oxidised slice of the non-energy feedstock (sourced oxidation fractions; ammonia excluded — its SMR CO₂ is in `co2_process_t`). |
| `co2_gas_export_credit_t` | float | tCO2/yr | NA = not applicable | **Negative** credit: recovered mill gas burned under a main-activity power plant's ETS permit. |
| `co2_other_t` | float | tCO2/yr | NA = not verified | Signed remainder `verified − process − vector-implied − feedstock-implied − export-credit` (reported, never redistributed). |

### Emissions reconciliation

| Column | Type | Unit | Nullability & NA meaning | Domain / notes |
|---|---|---|---|---|
| `emissions_t_co2` | float | tCO2/yr | NA = no emissions figure at all | Headline CO₂: the reported figure where one exists, else the calculated one. |
| `emissions_calc_t_co2` | float | tCO2/yr | NA = not computed | Bottom-up calculated CO₂. |
| `emissions_reported_t_co2` | float | tCO2/yr | NA = no reported/audited figure | Reported/audited CO₂ used in reconciliation. |
| `emissions_basis` | str | — | non-null | Which figure `emissions_t_co2` used: `ets_verified` / `eprtr_reported` / `calculated` / `climate_trace` / `none`. |
| `emissions_reconcile_ratio` | float | — | NA = no reconciliation performed | Dimensionless `reported ÷ calculated` ratio (flags divergence; NA paired with `co2_residual_class`/`co2_calc_residual_t`). |
| `co2_calc_residual_t` | float | tCO2/yr | NA = no calc-vs-verified comparison | Calculated minus verified residual. |
| `co2_residual_class` | str | — | NA = residual not classified (no comparison) | Classified residual: `within_band` / `circular` / `park_scope_transfer` / `biogenic_fuel_share` / `site_scope_multi_unit` / `route_scope_gap`. |

### Basis and quality flags

| Column | Type | Unit | Nullability & NA meaning | Domain / notes |
|---|---|---|---|---|
| `energy_calibration_basis` | str | — | non-null | Which split weight the fuel carriers used: `verified_co2` (WP5 calibration on, plant natively verified) / `production_intensity` (generic intensity). |
| `data_completeness` | str | — | non-null | What the plant actually brought: `production+co2` / `co2_only` / `production_only` / `none`. |
| `quantity_confidence` | str | — | non-null | Legacy quantity-quality flag (retained; twin of `data_basis`): `consistent` / `unmatched` / `eprtr-reported` / `divergent` / `indicative` / `ets-only`. |
| `data_basis` | str | — | non-null | **Quantity-derivation axis**, graded on how the tonnage/emission was derived (not on a merely-merged feed), finest first: `bottom_up:ets_consistent` › `bottom_up:ets_indicative` › `bottom_up:ets_only` › `bottom_up:eprtr_reported` › `bottom_up:emissions_consistent` › `bottom_up:capacity_modelled` › `bottom_up:reported` › `mixed:ct_vs_ets_divergent` › `top_down:ct_modelled` › `top_down:modelled_activity` › `unknown`. `unknown` is declared and reserved (a basis we cannot evidence) but is **not written in this build**. |
| `subprocess_basis` | str | — | non-null | **Carrier-mix axis** (orthogonal to `data_basis`): `real` (route token from a real per-plant/activity source) / `share_estimate` (published national share) / `none` (bare sector key). |

### Chemicals-pool découpage (enrichment only, no siting)

| Column | Type | Unit | Nullability & NA meaning | Domain / notes |
|---|---|---|---|---|
| `pool_nace_class` | str | — | NA = not a pooled chemicals row | NACE sub-class label (e.g. `organic basic chemicals`, `inorganic basic chemicals`, `fertilizers & nitrogen`, `industrial gases`). |
| `pool_products` | str | — | NA = no explicit product tag | Product tag for a pool anchor row (e.g. `ethylene`, `ammonia`, `butadiene+elastomers`). |
| `pool_product_family` | str | — | NA = not a pooled chemicals row | Coarse family (e.g. `organic_basic`, `inorganic`, `plastics`, `fertilizers`, `industrial_gases`, `fine_chemicals`, `olefins`, `ammonia`, `other_chemicals`). |

### Energy vectors (bottom-up recipe, pre-anchoring)

Delivered final energy per carrier on the master's process-sector taxonomy.
These are **not** the anchored totals (use the carrier files for those). Four
side slices carry their own accounting basis and are excluded from final-energy
sums.

| Column | Type | Unit | Nullability & NA meaning | Domain / notes |
|---|---|---|---|---|
| `electricity_demand_mwh_per_yr` | float | MWh/yr | NA = no electricity recipe | Delivered electricity. |
| `methane_demand_mwh_per_yr` | float | MWh/yr | NA = no methane recipe | Delivered natural gas. |
| `coal_demand_mwh_per_yr` | float | MWh/yr | NA = no coal recipe | Delivered solid fossil fuel (includes BF-BOF reductant carbon). |
| `oil_demand_mwh_per_yr` | float | MWh/yr | NA = no oil recipe | Delivered oil & petroleum products (includes the fossil waste-fuel slice). |
| `biomass_demand_mwh_per_yr` | float | MWh/yr | NA = no biomass recipe | Delivered primary solid biofuel. |
| `heat_demand_mwh_per_yr` | float | MWh/yr | NA = no process-heat recipe (most rows) | Useful process heat of ammonia, refinery, olefins and steel plants (production x route intensity). It is made from the fuels in the vectors above, so it is never added to them, to the process-heat bands or to an energy total. |
| `h2_demand_t_per_yr` | float | t/yr | NA = no hydrogen use | Hydrogen demand, in tonnes (mass, not MWh). |
| `feedstock_demand_mwh_per_yr` | float | MWh/yr | NA = no feedstock (non-cracker/ammonia rows) | Non-energy feedstock use (`accounting_basis=non_energy`); excluded from final-energy sums. |
| `waste_fuel_fossil_mwh` | float | MWh/yr | NA = no waste co-processing | Fossil RDF/SRF slice booked inside the oil vector, priced at the dedicated waste CO₂ factor. |
| `waste_fuel_bio_residual_mwh` | float | MWh/yr | NA = none | Biogenic sub-slice of `waste_fuel_fossil_mwh` (ETS zero-rates it; netted to CO₂ factor zero, energy stays booked). |
| `recovered_gas_mwh` | float | MWh/yr | NA = not a BF-BOF fleet row | COG/BFG/BOF gas at CO₂ factor zero (carbon already in the coal reductant vector). Its own column, not one of the five carriers. |

### Waste-heat potential and process-heat demand

| Column | Type | Unit | Nullability & NA meaning | Domain / notes |
|---|---|---|---|---|
| `heat_excess_100_200c_gwh` | float | GWh/yr | NA = no waste-heat estimate | Waste-heat potential, 100–200 °C band. |
| `heat_excess_200_500c_gwh` | float | GWh/yr | NA = no waste-heat estimate | Waste-heat potential, 200–500 °C band. |
| `heat_excess_above_500c_gwh` | float | GWh/yr | NA = no waste-heat estimate | Waste-heat potential, >500 °C band. |
| `heat_excess_total_gwh` | float | GWh/yr | NA = no waste-heat estimate | Total waste-heat potential. |
| `heat_excess_source` | str | — | NA where no estimate | Basis: `manz2018_production` (primary), `hotmaps_2014` (fallback), `estimated:N%_of_fuel` (last resort), or a blended `manz2018_production\|hotmaps_xN.N` token. |
| `fuel_demand_gwh` | float | GWh/yr | NA = no Hotmaps fuel figure | Total fuel demand (Hotmaps), the denominator for the estimated waste-heat fraction. |
| `process_heat_lt100c_mwh` | float | MWh/yr | NA = no fuel to band (e.g. co2-only rows) | Process-heat demand, <100 °C band (Zazzera et al. 2025 shares). |
| `process_heat_100_500c_mwh` | float | MWh/yr | NA = no fuel to band | Process-heat demand, 100–500 °C band. |
| `process_heat_500_1000c_mwh` | float | MWh/yr | NA = no fuel to band | Process-heat demand, 500–1000 °C band. |
| `process_heat_gt1000c_mwh` | float | MWh/yr | NA = no fuel to band | Process-heat demand, >1000 °C band. |
| `electricity_direct_mwh` | float | MWh/yr | NA = no fuel to band | Direct-electricity (process) split from the same banding. |

### Time

| Column | Type | Unit | Nullability & NA meaning | Domain / notes |
|---|---|---|---|---|
| `year` | int | yr | non-null | Base year (2023 in this build). |

---

<!-- artifact: carrier_facility, carrier_nuts2 -->
## `carriers/<carrier>_facility.parquet` and `carriers/<carrier>_nuts2.parquet`

Nine carriers (`electricity`, `methane`, `heat`, `hydrogen`, `coal`, `oil`,
`biomass`, plus the two derived by-products `waste` and `recovered_gas`) at two
granularities → 18 files. Both granularities share one identical 19-column
schema. This is the **anchored, energy-complete** layer: it includes the
diffused demand of un-sited branches and residuals, so the conservation identity
holds exactly. Distinct from the master demand columns (see conventions).

On the `_nuts2` files `facility_id`, `name`, `lat`, `lon` are NA (region-level
rows); on the `_facility` files they carry plant identity where the row is a
tier-B plant and are NA for tier-C diffused rows.

| Column | Type | Unit | Nullability & NA meaning | Domain / notes |
|---|---|---|---|---|
| `nuts2_id` | str | — | non-null | NUTS-2 region code. |
| `facility_id` | str | — | NA on `_nuts2` rows and tier-C diffused rows | Plant identifier (joins to the master). |
| `name` | str | — | NA where no plant | Plant name. |
| `lat` | float | deg | NA where no plant coordinate | EPSG:4326 latitude. |
| `lon` | float | deg | NA where no plant coordinate | EPSG:4326 longitude. |
| `country` | str | — | non-null | ISO-2 (`GR`/`UK`). |
| `carrier` | str | — | non-null | One of the 9 carriers (equals the file's carrier). |
| `sector` | str | — | NA possible | Branch/sector label on the energy-balance taxonomy (e.g. `iron & steel`, `non-metallic minerals`) or a diffusion/residual label (e.g. `refinery own-use`, `iron & steel reductant`, `olefins feedstock`). |
| `production_t_per_yr` | float | t/yr | NA where not plant-resolved | Product output (carried through for tier-B plant rows). |
| `emissions_t_co2` | float | tCO2/yr | NA where none | Plant CO₂ carried through where available. |
| `demand_t_per_yr` | float | t/yr | NA except hydrogen (mass path) | Mass demand; populated only for the `hydrogen` carrier (H₂ tonnes). |
| `demand_mwh_per_yr` | float | MWh/yr | **non-null**, validated ≥ 0 | **The payload**: delivered demand of this carrier for this row. |
| `year` | int | yr | non-null | Base year. |
| `provenance` | str | — | non-null | **Frozen** human-readable rendering. Do not parse. |
| `method_tier` | str | — | non-null | Row quality tier. Only **B** (plant-level bottom-up: an energy-anchored split over a real register) and **C** (national level × proxy spatial shape — GVA/employment, population fallback) are written. **A** (measured sub-national), **S** (measured spatial shape) and **D** (distinct population fallback) are declared in the schema but never written by any current code path. |
| `shape_source` | str | — | NA on tier-B rows (no diffusion shape) | Spatial driver of a tier-C row: `gva` / `nace_c20_c21` / `population`. |
| `level_source` | str | — | NA possible | Where the level came from: `eurostat_branch_flow`, `eu_ets_verified`, `reported_production`, `ct_activity`, `plant-aggregate` (nuts2 roll-up), `none`. (`reported_capacity`, `emissions_bridge` are declared in code but not seen in this build.) |
| `confidence` | str | — | non-null (NA only on the small diffused residual) | Row confidence: `low` / `medium` / `high`. |
| `accounting_basis` | str | — | NA on GVA/employment-diffused tier-C rows | Separates delivered energy from special layers: `delivered` (summable final energy) / `useful` (process heat, grey H₂ — not summable with fuels) / `non_energy` (feedstock) / `reductant` (BF-BOF coke/coal reductant) / `own_use` (refinery energy-sector own-use). |

---

<!-- artifact: industry_sectors_national, industry_sectors_national_by_route -->
## `industry/sectors_national.parquet` and `industry/sectors_national_by_route.parquet`

Conservative roll-ups of the master to national level: `sectors_national` is
country × sector × product; `sectors_national_by_route` is the same split
additionally by production route. Both files carry the identical 62-column set
in this build (`route`/`primary_secondary` are present on both). Every extensive
column rolls up by summation (`min_count=1`, so an all-NaN cell stays NaN);
categorical pass-through columns collapse to the single member value, or the
literal token `mixed` when the group spans more than one value (the one
exception is `data_basis_dominant`, which is the *modal* `data_basis`).
Extensive columns not
re-described below carry the **same meaning and units as the master column of
the same name**; the two CO₂-split and molecule-allocation cautions apply
unchanged.

| Column | Type | Unit | Nullability & NA meaning | Domain / notes |
|---|---|---|---|---|
| `region_id` | str | — | non-null in this build | Aggregation region — the ISO-2 country code for national roll-ups. |
| `country` | str | — | non-null | ISO-2. |
| `sector` | str | — | non-null | One of the 31 sectors. |
| `product` | str | — | NA possible | Product label. |
| `route` | str | — | NA = no route (or key on `_by_route`) | Route token; `mixed` on `sectors_national` where a cell spans routes. |
| `primary_secondary` | str | — | NA = not applicable | `primary`/`secondary`/`mixed`. |
| `year` | int | yr | non-null | Base year. |
| `production_t_per_yr` | float | t/yr | NA where none | Summed production. |
| `capacity_t_per_yr` | float | t/yr | NA where none | Summed capacity. |
| `ct_emissions_t_co2` | float | tCO2/yr | NA where none | Summed Climate TRACE CO₂. |
| `verified_emissions_t_co2` | float | tCO2/yr | NA where none | Summed ETS-verified CO₂. |
| `reported_emissions_t_co2` | float | tCO2/yr | NA where none | Summed E-PRTR reported CO₂. |
| `emissions_t_co2` | float | tCO2/yr | NA where none | Summed headline CO₂. |
| `emissions_calc_t_co2` | float | tCO2/yr | NA where none | Summed calculated CO₂. |
| `emissions_reported_t_co2` | float | tCO2/yr | NA where none | Summed reported CO₂. |
| `electricity_demand_mwh_per_yr` | float | MWh/yr | NA where none | Summed master electricity recipe (pre-anchoring). |
| `methane_demand_mwh_per_yr` | float | MWh/yr | NA where none | Summed master methane recipe. |
| `coal_demand_mwh_per_yr` | float | MWh/yr | NA where none | Summed master coal recipe. |
| `oil_demand_mwh_per_yr` | float | MWh/yr | NA where none | Summed master oil recipe. |
| `biomass_demand_mwh_per_yr` | float | MWh/yr | NA where none | Summed master biomass recipe. |
| `heat_demand_mwh_per_yr` | float | MWh/yr | NA where none | Summed useful process heat (never added to the fuel vectors). |
| `h2_demand_t_per_yr` | float | t/yr | NA where none | Summed hydrogen demand (mass). |
| `feedstock_demand_mwh_per_yr` | float | MWh/yr | NA where none | Summed non-energy feedstock. |
| `waste_fuel_fossil_mwh` | float | MWh/yr | NA where none | Summed fossil waste-fuel slice. |
| `waste_fuel_bio_residual_mwh` | float | MWh/yr | NA where none | Summed biogenic waste-fuel residual. |
| `recovered_gas_mwh` | float | MWh/yr | NA where none | Summed recovered gases. |
| `heat_excess_100_200c_gwh` | float | GWh/yr | NA where none | Summed waste-heat potential, 100–200 °C. |
| `heat_excess_200_500c_gwh` | float | GWh/yr | NA where none | Summed waste-heat potential, 200–500 °C. |
| `heat_excess_above_500c_gwh` | float | GWh/yr | NA where none | Summed waste-heat potential, >500 °C. |
| `heat_excess_total_gwh` | float | GWh/yr | NA where none | Summed total waste-heat potential. |
| `fuel_demand_gwh` | float | GWh/yr | NA where none | Summed total fuel demand (Hotmaps). |
| `co2_verified_t` | float | tCO2/yr | NA where none | Summed verified CO₂ (decomposition input). |
| `co2_process_t` | float | tCO2/yr | NA where none | Summed process CO₂. |
| `co2_combustion_t` | float | tCO2/yr | NA where none | Summed combustion CO₂. |
| `co2_biogenic_t` | float | tCO2/yr | NA = no member filed both E-PRTR labels | Summed biogenic CO₂ (missing-not-zero convention survives the roll-up). |
| `eprtr_co2_t` | float | tCO2/yr | NA where none | Summed E-PRTR CO₂-to-air. |
| `process_heat_lt100c_mwh` | float | MWh/yr | NA where none | Summed process heat, <100 °C. |
| `process_heat_100_500c_mwh` | float | MWh/yr | NA where none | Summed process heat, 100–500 °C. |
| `process_heat_500_1000c_mwh` | float | MWh/yr | NA where none | Summed process heat, 500–1000 °C. |
| `process_heat_gt1000c_mwh` | float | MWh/yr | NA where none | Summed process heat, >1000 °C. |
| `electricity_direct_mwh` | float | MWh/yr | NA where none | Summed direct-electricity process split. |
| `co2_vector_implied_t` | float | tCO2/yr | NA where none | Summed vector-implied CO₂ (alternative split — do not add to process+combustion). |
| `co2_feedstock_implied_t` | float | tCO2/yr | NA where none | Summed feedstock-implied CO₂. |
| `co2_gas_export_credit_t` | float | tCO2/yr | NA where none | Summed (negative) gas-export credit. |
| `co2_other_t` | float | tCO2/yr | NA where none | Summed signed remainder. |
| `co2_calc_residual_t` | float | tCO2/yr | NA where none | Summed calc-vs-verified residual. |
| `production_ethylene_t_per_yr` | float | t/yr | NA where none | Summed ethylene allocation (allocation of production; do not add). |
| `production_propylene_t_per_yr` | float | t/yr | NA where none | Summed propylene allocation. |
| `production_butadiene_t_per_yr` | float | t/yr | NA where none | Summed butadiene allocation. |
| `n_facilities` | int | — | NA possible | Number of plants in the cell. |
| `data_basis_dominant` | str | — | NA possible | Modal `data_basis` over the cell (same vocabulary as the master `data_basis`). |
| `process` | str | — | NA where none | Modal process; `mixed` if heterogeneous (see master `process`). |
| `heat_excess_source` | str | — | NA where none | Modal waste-heat basis; `mixed` if heterogeneous (see master `heat_excess_source`). |
| `emissions_basis` | str | — | NA where none | Modal emissions basis; `mixed` if heterogeneous (see master `emissions_basis`). |
| `co2_residual_class` | str | — | NA where none | Modal residual class; `mixed` if heterogeneous (see master `co2_residual_class`). |
| `energy_calibration_basis` | str | — | NA where none | Modal calibration basis; `mixed` if heterogeneous (see master). |
| `co2_basis` | str | — | NA where none | Modal CO₂ split basis; `mixed` if heterogeneous (see master `co2_basis`). |
| `pool_nace_class` | str | — | NA = no pooled chemicals member | Modal pool NACE class; `mixed` if heterogeneous. |
| `pool_product_family` | str | — | NA = no pooled chemicals member | Modal pool family; `mixed` if heterogeneous. |
| `pool_products` | str | — | NA = no pooled product tag | Modal pool product tag. |
| `bottom_up_share` | float | — | NA possible | Production-weighted fraction of the aggregate carried by tier-B rows (0–1, 3 dp). **Not** a conserving quantity — do not sum. |
| `granularity` | str | — | NA possible | Effective roll-up level; `national` in these files (of `facility`/`nuts3`/`nuts2`/`nuts1`/`national`). |

---

<!-- artifact: industry_sectors_nuts2 -->
## `industry/sectors_nuts2.parquet`

Region × sector × carrier roll-up of the anchored carrier layer. 7 columns.

| Column | Type | Unit | Nullability & NA meaning | Domain / notes |
|---|---|---|---|---|
| `nuts2_id` | str | — | NA possible | NUTS-2 region code. |
| `country` | str | — | non-null | ISO-2 (`GR`/`UK`). |
| `sector` | str | — | non-null | Branch/sector on the energy-balance taxonomy. |
| `carrier` | str | — | non-null | One of the 9 carriers. |
| `accounting_basis` | str | — | NA possible | Which basis the cell is on: `delivered`, `useful`, `non_energy`, `reductant` or `own_use`. NA on a tier-C diffused row. **Filter on it before summing** — see the note above the table. |
| `demand_mwh_per_yr` | float | MWh/yr | **non-null**, ≥ 0 | Demand of this carrier for the region×sector×basis cell, on that basis (anchored layer, tiers B+C). |
| `n_facilities` | int | — | NA possible | Number of plants contributing to the cell. |
| `year` | int | yr | non-null | Base year. |

<!-- end-artifacts -->

---

## `industry/out_of_scope.parquet` — installations the model does not cover

One row per installation removed from the register, either by the EU-ETS
classifier (a coke oven with NACE 19.10, an iron-ore pellet plant with NACE 07.10)
or by `data/site_overrides.csv`. It makes no product of any model sector (a coke
oven, an iron-ore pellet plant, a lignite briquetting works, an oil terminal, a
shale-oil retort, a car-component plant), or it has closed. Its verified CO2 is
listed here instead of vanishing from the register.

| column | type | unit | null means | meaning |
|---|---|---|---|---|
| `facility_id` | str | — | never null | The source row's id. |
| `name` | str | — | NA = unnamed | The name the source gives. |
| `country` | str | — | NA = unplaced | ISO-2 country. |
| `former_sector` | str | — | NA = unclassified | The sector the source filed it under; for a classifier removal, the steel its EU-ETS activity alone gave. |
| `reason` | str | — | never null | `coke_oven`, `ore_pelletising`, `lignite_briquetting`, `oil_terminal`, `shale_oil`, `no_model_sector`, or `closed_from_<year>`. |
| `emissions_t_co2` | float | tCO2/yr | NA = no figure | The source's emissions (EU-ETS verified for a permit). |
| `capacity_t_per_yr` | float | t/yr | NA = none | The source's capacity. |
| `source` | str | — | NA | The source register. |
| `citation` | str | — | never null | The curation's evidence, or the classification rule and its source. |

## `manifest.json` — build metadata

A single JSON object recording what the version is and what it was built from.
Top-level keys:

- `version`, `built_at` (UTC ISO-8601), `industryforge_version`, `year`,
  `countries`, `carriers` — the build scope.
- `git_commit` — `{sha, dirty, untracked_files}`: the commit the build ran from,
  whether tracked files differed from it, and how many files in the checkout are
  not in git at all; `null` outside a git checkout. The last is recorded because
  a build that reads a data file which was never committed is not reproducible
  from `sha` either, and a tracked-only check reported it as clean. Builds before
  2026-09-13 carry no commit, and those before 2026-09-25 no `untracked_files`.
- `grade` — worst QA status across all checks (`pass`/`warn`/`fail`; `n/a` never
  surfaces as the grade). The canonical build grades **`warn`**.
- `resolution_config` — `{sha256, content}`: the verbatim text and hash of
  `config/resolution.yaml` (the level-resolution policy), a reproducibility
  handle.
- **`source_vintages`** — a map of *source key → human-readable vintage line*
  (`"last fetch <UTC ISO>; vintage <v>"`), one per upstream source actually
  pulled. In the canonical build the keys are `climate_trace`,
  `eurostat_nrg_bal_c`, `eurostat_refinery_intake`, `jrc_idees`,
  `jrc_idees_industry_energy`, `prodcom_air_separation`, `prodcom_aromatics`,
  `prodcom_methanol`, `prodcom_olefins`, `uk_ets`, `eutl`, `eutl_register_slim`.
  This block is the "which release of each source" record; read it to know
  exactly what fed a version.
- `data_origin` — `{live, staged, fallback, fallback_keys}` counts of how each
  `(source, key)` was obtained.
- `sources_read` — list, one record per `(source, key)`: origin, row count,
  staged-file write time.
- `sources_used` — per-carrier provenance summary (TWh by contributing source
  bucket) of the anchored nuts2 frame.
- `artifacts` — map of *relative parquet path → {rows, sha256}*: content-addressed
  integrity for every parquet in the version directory.
- `reconciliation` — per-carrier deviation records vs the Eurostat industry
  branch share (bottom-up vs Eurostat MWh, and percentage deviations).
- `anchor_coverage` — list, one record per sector: `{sector, year,
  reported_countries, reported_mt, sources, fallback}`. States, per sector,
  whether that year's production level came from a reported statistic or from a
  fallback tier. Reading this before using a non-reference year is the
  recommended first step.
- `licence_notes` — one entry per input whose licence needed recording:
  `climate_trace` and `eutl_euets_info` (CC BY 4.0), `eurostat` (EU open data),
  `dukes_uk` (OGL v3), `lma_aluminium` (Light Metal Age; redistribution of the
  derived subset permitted in writing 2026-09-12) and `bfe_ofen_enstat_ch`
  (BFE/OFEN, re-use granted in writing 2026-09-08 against a fixed credit line).
  Still a partial record — the full input licence audit is tracked in the
  manuscript, not here — but it is now the same set the build writes:
  `test_data_dictionary_lists_every_licence_note` fails if the two drift.

- **`out_of_scope`**: `rows`, `rows_by_source`, `emissions_t_co2` (the verified CO2
  of the removed ETS permits; copies from other sources are listed, not summed) and
  `by_reason` (rows and CO2 per
  reason) of `industry/out_of_scope.parquet`.

## `qa_report.json` — automated quality checks

A JSON object `{"grade": <worst status>, "checks": [ … ]}`. The deposited
EU-30 2023 build (`eu30_2023_gate`) carries **94** checks; grade **`warn`**
(75 `pass`, 14 `warn`, 5 `n/a`). Two further checks were added after that
build and will appear in builds made after them: `rollup_conservation` on
2026-09-23, and a second `rollup_conservation` record under scope
`industry_by_route` on 2026-09-25, covering the by-route roll-up that until
then had no check at all. The figure above is what the measured build holds,
not a prediction about the next one.
The count is a property of a build, not a constant: it grows as checks are
added, and a smaller country selection runs fewer of them.

Each check record has exactly: `name`, `scope`, `status`, `value`, `threshold`,
`detail`.

- **`status` vocabulary (grade vocabulary):** `pass` / `warn` / `fail` / `n/a`.
  The overall `grade` is the worst non-`n/a` status; `n/a` alone grades `pass`.
- **`name` vocabulary (the check catalogue):** `schema`, `level_identity`,
  `no_double_count`, `single_method_per_cell`, `anchor_deviation`,
  `country_coverage`, `scope_coverage`, `tier_composition`, `vs_jrc_idees`,
  `anchor_presence`, `anchor_staleness`, `production_energy_consistency`,
  `quantity_confidence`, `no_suspected_duplicates`, `plant_identity`,
  `industry_source_coverage`, `nuts_geometry_integrity`, `data_origin`,
  `aluminium_route_evidence`, `carrier_ids_in_master`, `unplaced_energy`,
  `sector_nace_consistency`, `refinery_identity`, `cracker_identity`,
  `unadjudicated_name_pairs`, `eutl_coverage`, `above_capacity`, `permit_spread`.
- **`scope`** identifies what the check ran on: a carrier (`electricity`), a
  carrier granularity (`electricity/facility`, `electricity/nuts2`), `industry`,
  `industry/sectors`, or `build`.
- `value` and `threshold` are numeric where the check is quantitative (e.g.
  `level_identity` reports the relative deviation against threshold `1e-06`;
  `anchor_deviation` warns > 5 %, fails > 25 %; `tier_composition` warns when
  tier C+D exceeds 60 % of a carrier), else `null`. `detail` is a free-text
  explanation.

---

## Appendix — closed vocabularies at a glance

Harvested from the code frozensets/declared sets (`industryforge/provenance.py`,
`industryforge/dataset/schema.py`, `industryforge/dataset/quality.py`) and
cross-checked against the deposited data. "declared-only" = the code admits the
value but no current path writes it in this build.

- **`production_derivation`** (`provenance.DERIVATIONS`): source_reported,
  from_emissions, from_capacity, national_reconciled, none.
- **`merge_events`** (`provenance.EVENTS`): emis_from_production, prod_from_emis,
  coords_nulled, coords_outermost_region, pool_transfer, asset_merged, doublon_crosswalk,
  plant_identity, site_override,
  sector_by_activity_default, processing_site, verified_swap,
  prod_capacity_est, emissions_consistent, prod_capacity_cf, nulled_phantom,
  capped_to_emissions, capped_to_capacity, verified_dup_dropped,
  seeded_from_verified_co2, reconciled_reported, reconciled_residual,
  ct_pool_prod_nulled, downstream_withheld, eprtr_facility_scope_dropped.
- **`subprocess_method_source`** / **`subprocess_basis`**: real, share_estimate,
  none.
- **`method_tier`**: B, C written; **A, S, D declared-only**.
- **`data_basis`**: bottom_up:ets_consistent, bottom_up:ets_indicative,
  bottom_up:ets_only, bottom_up:eprtr_reported, bottom_up:emissions_consistent,
  bottom_up:capacity_modelled, bottom_up:reported, mixed:ct_vs_ets_divergent,
  top_down:ct_modelled, top_down:modelled_activity; **unknown declared-only**.
- **`quantity_confidence`**: consistent, unmatched, eprtr-reported, divergent,
  indicative, ets-only.
- **`co2_basis`**: process_benchmark, no_process_benchmark, no_production,
  no_reported_co2, co2_only_lime_calcination_split; **benchmark_exceeds_verified
  declared-only**.
- **`co2_residual_class`**: within_band, circular, park_scope_transfer,
  biogenic_fuel_share, site_scope_multi_unit, route_scope_gap.
- **`emissions_basis`**: ets_verified, eprtr_reported, calculated, climate_trace,
  none.
- **`energy_calibration_basis`**: verified_co2, production_intensity.
- **`data_completeness`**: production+co2, co2_only, production_only, none.
- **`accounting_basis`**: delivered, useful, non_energy, reductant, own_use.
- **`method_tier` carrier axes** — `shape_source`: gva, nace_c20_c21,
  population; `level_source`: eurostat_branch_flow, eu_ets_verified,
  reported_production, ct_activity, plant-aggregate, none (**reported_capacity,
  emissions_bridge declared-only**); `confidence`: low, medium, high.
- **`coord_confidence`**: low, high.
- **`granularity`** (`granularity._LEVELS`): facility, nuts3, nuts2, nuts1,
  national.
- **QA `status`**: pass, warn, fail, n/a.
</content>
</invoke>
