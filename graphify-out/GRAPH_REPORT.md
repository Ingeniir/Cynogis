# Graph Report - cynogis  (2026-12-03)

## Corpus Check
- 197 files · ~172,116 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 4 file(s) not represented in the graph (top: (none) 3, .csv 1)

## Summary
- 3671 nodes · 10844 edges · 142 communities (119 shown, 23 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 1033 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `aa18fc0c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- BridgeError
- tools/webservices.py
- report.py
- common.py
- test_delineate_landcover_tool.py
- test_landcover_prepare.py
- landcover_classify.py
- Métriques paysagères
- Documentation projet
- shapefile.py
- test_persist_features.py
- test_landcover_segmentation_task.py
- pathlib
- Rule
- Coefficients de surface
- colors.py
- CynogisPlugin
- integration/test_landcover_simplify.py
- get_vector_layer
- feature_request
- JobManager
- test_jobs.py
- palettes.py
- core/proximity.py
- test_project_audit.py
- Journal d'édition
- test_fielddata.py
- FakeExecutor
- compute_breaks
- test_bridge_lifecycle.py
- test_landcover_outputs_purge.py
- test_object_features.py
- core/landcover_simplify.py
- core/taxref.py
- Résolution des recouvrements
- allocate
- LandcoverStepTask
- Catalogue d'algorithmes
- test_landcover_task_finished.py
- core/landcover_quality.py
- landcover_cleanup.py
- Historique des styles
- persist.py
- HABREF
- Tests de style
- core/stakes.py
- ErrorCode
- Schéma des paramètres
- logging
- landcover_outputs.py
- _rewrite
- Tests zonage
- test_prepare_landcover_tool.py
- LandcoverControl
- Feuille de route
- test_landcover_guard.py
- test_evaluate_landcover_tool.py
- test_landcover_segment.py
- Dispatcher
- tasks.py
- run_cleanup_steps
- test_landcover_delineate.py
- test_landcover_merge.py
- fetch_wfs_layer
- contrast_ratio
- _finish_detached_job
- run_now
- describe
- jobs.py
- test_dispatcher.py
- dataclasses
- test_connection.py
- app.py
- FakeSocket
- Guide d'installation
- plugin_env
- Règles métier réglementaires
- core/landscape.py
- tools/project_audit.py
- pytest
- find_source_file
- Règles d'architecture
- test_referentials.py
- Adding a tool (@tool decorator, Param, docstring)
- prepare_expression
- math
- _sources
- test_landcover_trace.py
- Commandes de dev
- RefusingTaskManager
- Métadonnées plugin
- Liste blanche algorithmes
- Débogage
- Fin de tâche graphify
- Venv vs Python QGIS
- Compatibilité Qt
- Fichiers locaux
- cynogis-server
- protocol.py
- test_destroy_confirmation.py
- Phase 1 : Fiabilite des calculs de surface
- check_surfaces.py
- Security rules (no bypass, no overwrite, no sensitive species/cadastral data)
- Phase 3 : Tracabilite et confidentialite
- BridgeError
- install.ps1
- regulatory_prescan
- ToolError
- Recorder
- BridgeServer
- simplify_landcover
- Iface
- test_plugin_unload_detaches_real_job_manager
- _status
- _segmentation_manager
- Executor
- core/terrain.py
- render_map
- Zoning
- _Sampler
- audit.py
- get_palette
- _build_preparation_step
- make_confirmer
- os
- FakeBridgeServer
- Provenance
- build_obia_calibration_fixture.py
- check_geometries
- json
- test_landcover_persist.py
- list_style_options
- format_number
- execute_pyqgis
- assess
- list_coefficients
- RecordingJobs

## God Nodes (most connected - your core abstractions)
1. `ToolError` - 257 edges
2. `ErrorCode` - 229 edges
3. `ToolResult` - 118 edges
4. `get_vector_layer()` - 107 edges
5. `feature_request()` - 75 edges
6. `geometry_kind()` - 62 edges
7. `Level` - 60 edges
8. `require_field()` - 60 edges
9. `distance_area()` - 58 edges
10. `to_json_value()` - 57 edges

## Surprising Connections (you probably didn't know these)
- `test_response_encode_job_id()` --uses--> `Response`  [INFERRED]
  tests/unit/test_jobs.py → plugin/cynogis/bridge/protocol.py
- `test_annulation_reconnue_par_les_jobs()` --uses--> `LandcoverCancelledError`  [INFERRED]
  tests/unit/test_landcover_execution.py → plugin/cynogis/core/landcover_execution.py
- `test_history_pop_vide()` --uses--> `StyleHistory`  [INFERRED]
  tests/unit/test_style.py → plugin/cynogis/core/stylehistory.py
- `test_diagnostics_une_seule_graine()` --uses--> `SlicConfig`  [INFERRED]
  tests/integration/test_landcover_persist.py → plugin/cynogis/landcover_processing/segment.py
- `test_diagnostics_valeurs_connues()` --uses--> `SlicConfig`  [INFERRED]
  tests/integration/test_landcover_persist.py → plugin/cynogis/landcover_processing/segment.py

## Import Cycles
- 3-file cycle: `plugin/cynogis/__init__.py -> plugin/cynogis/plugin.py -> plugin/cynogis/tools/landcover_simplify.py -> plugin/cynogis/__init__.py`
- 3-file cycle: `plugin/cynogis/__init__.py -> plugin/cynogis/plugin.py -> plugin/cynogis/tools/system.py -> plugin/cynogis/__init__.py`
- 4-file cycle: `plugin/cynogis/__init__.py -> plugin/cynogis/plugin.py -> plugin/cynogis/tools/landcover.py -> plugin/cynogis/core/landcover_trace.py -> plugin/cynogis/__init__.py`

## Hyperedges (group relationships)
- **Déploiement d'un poste (partage, plugin, serveur, client MCP)** — installation_network_share, installation_private_qgis_repo, installation_uv_tool_install, installation_cynogis_server_exe, installation_mcp_client_setup, installation_verification_ping [EXTRACTED 1.00]
- **Chaîne d'exécution d'un appel MCP** — raport_serveur_mcp_generique, raport_pont_tcp_jsonlines, raport_flux_appel_simple, raport_flux_traitement_long_job, raport_outils_internes [EXTRACTED 1.00]
- **Garde-fous de sécurité Cynogis** — raport_niveaux_permission, raport_confirmation_humaine_destroy, raport_liste_blanche_algorithmes, raport_sorties_jamais_ecrasees, raport_journal_audit, raport_journal_edition, raport_confidentialite_champs_sensibles [EXTRACTED 1.00]
- **Non-negotiable regulatory business rules** — claude_territory_crs, claude_area_measurement_rule, claude_surface_3d_rule, claude_natura2000_exclusion, claude_regulatory_thresholds_config, claude_deterministic_prediagnostic [EXTRACTED 1.00]
- **Regles metier codifiees par la phase 2** — claude_natura2000_exclusion, claude_deterministic_prediagnostic, docs_roadmap_phase2_reglementaire [INFERRED 0.85]
- **Règles métier sur les surfaces et le pré-diagnostic** — raport_surfaces_ellipsoidales, raport_fusion_avant_somme, raport_surface_3d, raport_regulatory_prescan, raport_territoires_reunion_mayotte, raport_natura_2000_exclu [INFERRED 0.85]
- **Fiabilite des surfaces (regles, roadmap 1.1-1.3, helpers)** — docs_roadmap_1_1_reference_tests, docs_roadmap_1_2_forbid_4326, docs_roadmap_1_3_surface_method, plugin_cynogis_tools_common_area_m2, plugin_cynogis_tools_common_area_method [INFERRED 0.95]

## Communities (142 total, 23 thin omitted)

### Community 0 - "BridgeError"
Cohesion: 0.14
Nodes (17): BridgeResult, CatalogClient, test_catalogue_relu_seulement_si_le_pont_change(), test_wait_job_annule_dans_qgis(), scenario(), install_client(), ScriptedClient, test_bridge_failure_does_not_confirm_stop() (+9 more)

### Community 1 - "tools/webservices.py"
Cohesion: 0.06
Nodes (47): is_natura2000_layer(), mentions_natura2000(), capabilities_url(), catalog(), check_url(), _child_text(), _children_text(), choose_crs() (+39 more)

### Community 2 - "report.py"
Cohesion: 0.11
Nodes (20): build_html(), build_markdown(), _escape_cell(), _image_src(), normalize_sections(), normalize_table(), table_to_rows(), sections() (+12 more)

### Community 3 - "common.py"
Cohesion: 0.13
Nodes (7): Level, tool(), decorator(), Param, Cynogis Plugin Icon (icon.svg), Green Map Location Pin, register_detail_provider()

### Community 4 - "test_delineate_landcover_tool.py"
Cohesion: 0.08
Nodes (44): abort_test_process(), capturing_engine(), engine(), controlled_engine(), environment(), final_response(), done(), guard_free() (+36 more)

### Community 5 - "test_landcover_prepare.py"
Cohesion: 0.06
Nodes (60): PrepareLandcover, PreparationConfig, _crs_wkt(), expect_busy_start(), guard_free(), isolated(), make_obia_dispatcher(), obia() (+52 more)

### Community 6 - "landcover_classify.py"
Cohesion: 0.08
Nodes (36): check_validity(), classify(), _code(), Condition, _expected(), load_rules(), _number(), _parse_radiometry() (+28 more)

### Community 7 - "Métriques paysagères"
Cohesion: 0.06
Nodes (34): circularity(), division_index(), dominance(), edge_density(), effective_mesh_size(), elongation(), fractal_dimension(), interpret_metrics() (+26 more)

### Community 8 - "Documentation projet"
Cohesion: 0.05
Nodes (49): Alignement de version (0.1.0, build_plugin --bump, test_version), Architecture deux processus (serveur MCP + plugin QGIS via pont TCP), Catalogue des outils (105 + 4 internes), Catalogue d'outils relayé et cache tools_cache.json, Compatibilité QGIS 3.38+ (Qt5) et 4.x (Qt6) via compat.py, Confidentialité : masquage des champs sensibles (privacy.py), Confirmation humaine DESTROY (register_detail_provider), ~/.cynogis/connection.json (découverte du pont) (+41 more)

### Community 9 - "shapefile.py"
Cohesion: 0.05
Nodes (34): coerce_record(), coerce_value(), FieldType, _parse_date(), resolve_type(), sanitize_field_name(), truncate_field_names(), companion_paths() (+26 more)

### Community 10 - "test_persist_features.py"
Cohesion: 0.09
Nodes (24): case(), islands(), _prepare(), sample(), _texture(), _altered_reread(), _chain(), _failing_replace() (+16 more)

### Community 11 - "test_landcover_segmentation_task.py"
Cohesion: 0.10
Nodes (40): _abort(), _aoi_wkb(), _blocking(), controlled_until_cancelled(), expect_busy(), guard_free(), isolated(), make_dispatcher() (+32 more)

### Community 12 - "pathlib"
Cohesion: 0.08
Nodes (20): coarse_window(), compare_aoi_area(), library_versions(), ortho_fingerprint(), parse_acquisition_date(), traceability(), unit_provenance(), validate_nir_band() (+12 more)

### Community 14 - "Coefficients de surface"
Cohesion: 0.09
Nodes (25): CoefficientSpec, compute_all(), coverage_ratio(), density(), floor_area_ratio(), footprint_ratio(), interpret(), _key() (+17 more)

### Community 15 - "colors.py"
Cohesion: 0.12
Nodes (15): darken(), interpolate_ramp(), lighten(), mix(), parse_color(), to_hex(), to_rgba_string(), test_interpolate_ramp_extremites_conservees() (+7 more)

### Community 16 - "CynogisPlugin"
Cohesion: 0.09
Nodes (6): new_token(), remove_connection_file(), write_connection_file(), classFactory(), CynogisPlugin, remove_and_release_connection()

### Community 17 - "integration/test_landcover_simplify.py"
Cohesion: 0.08
Nodes (40): add_pays_code(), area(), by_class(), copy_real(), coverage_a(), coverage_from_wkt(), coverage_validate(), ellipsoidal() (+32 more)

### Community 18 - "get_vector_layer"
Cohesion: 0.06
Nodes (26): _allowed(), describe_algorithm(), run_algorithm(), get_raster_layer(), kernel_density_points(), _style(), buffer(), dissolve() (+18 more)

### Community 19 - "feature_request"
Cohesion: 0.03
Nodes (73): Pacer, get_class(), is_sensitive_field(), mask_sensitive(), sensitive_fields(), to_float(), convert_area(), convert_length() (+65 more)

### Community 20 - "JobManager"
Cohesion: 0.16
Nodes (4): collecting(), Job, JobManager, test_cancel_all_continues_after_one_job_fails()

### Community 21 - "test_jobs.py"
Cohesion: 0.08
Nodes (50): LandcoverCancelledError, _audited(), boucle(), calcul(), effacer(), erreur_avant(), lecture(), make() (+42 more)

### Community 22 - "palettes.py"
Cohesion: 0.11
Nodes (12): distinct_colors(), validate_colors(), with_alpha(), landscape_palette(), register_palette(), resolve_colors(), validate_palette(), test_distinct_colors_sans_doublon() (+4 more)

### Community 23 - "core/proximity.py"
Cohesion: 0.14
Nodes (12): distance_matrix(), nearest(), _order_key(), ordered_ring(), setback_status(), test_distance_matrix_cases_absentes(), test_nearest_egalite_reproductible(), test_nearest_k_et_distance_max() (+4 more)

### Community 24 - "test_project_audit.py"
Cohesion: 0.15
Nodes (23): audit(), build_sections(), duplicate_name_findings(), _finding(), layer_findings(), add(), project_findings(), severity_counts() (+15 more)

### Community 25 - "Journal d'édition"
Cohesion: 0.10
Nodes (11): check_batch_size(), EditEntry, EditJournal, journal(), test_check_batch_size(), test_clear_cible(), test_count_for_operations(), test_describe_summary_lisible() (+3 more)

### Community 26 - "test_fielddata.py"
Cohesion: 0.13
Nodes (12): column_key(), parse_count(), parse_date(), parse_number(), read_csv(), standardize(), suggest_columns(), test_colonnes_kobo() (+4 more)

### Community 27 - "FakeExecutor"
Cohesion: 0.10
Nodes (15): AlgCall, note(), FakeExecutor, job_invalide(), mesure_invalide(), _spy_manager(), generator(), test_apres_detachement_le_finisseur_n_est_plus_appele() (+7 more)

### Community 28 - "compute_breaks"
Cohesion: 0.13
Nodes (20): clean_values(), compute_breaks(), _dedupe(), equal_interval(), natural_breaks(), pretty_breaks(), quantile_breaks(), standard_deviation_breaks() (+12 more)

### Community 29 - "test_bridge_lifecycle.py"
Cohesion: 0.23
Nodes (12): FakeDispatcher, FakeListener, make_bridge(), patched(), request_line(), spin(), test_bridge_no_dispatch_after_stop_request(), test_bridge_socket_failure_does_not_block_others_and_is_retained() (+4 more)

### Community 30 - "test_landcover_outputs_purge.py"
Cohesion: 0.08
Nodes (26): foreign_pyqgis_reason(), skip_if_foreign_pyqgis(), age(), deleted_names(), env(), junction(), outside(), refusals() (+18 more)

### Community 31 - "test_object_features.py"
Cohesion: 0.10
Nodes (35): _adjacency(), extract_object_features(), ObjectFeatures, _pixel_area(), assert_invariants(), assert_matches_oracle(), _FloatSubclass, _IntSubclass (+27 more)

### Community 32 - "core/landcover_simplify.py"
Cohesion: 0.09
Nodes (17): area_drift(), compare_units(), node_grid_rings(), _positive(), resolve_tolerance(), total_preserved(), test_area_drift_per_class_and_two_percent_threshold(), test_bad_pixel_size_is_refused() (+9 more)

### Community 33 - "core/taxref.py"
Cohesion: 0.08
Nodes (22): _columns(), find_file(), match_taxa(), name_key(), open_table(), read_statuses(), Statuses, Taxon (+14 more)

### Community 34 - "Résolution des recouvrements"
Cohesion: 0.10
Nodes (17): _comparable(), half_plane_corners(), needs_priority_field(), rank_records(), summarize_resolution(), _as_multipolygon(), _closer_parts(), records() (+9 more)

### Community 35 - "allocate"
Cohesion: 0.25
Nodes (6): allocate(), unit_id(), test_allocation_egale_et_strate_vide(), test_allocation_impossible(), test_allocation_proportionnelle(), test_unit_id()

### Community 36 - "LandcoverStepTask"
Cohesion: 0.08
Nodes (8): LandcoverStepTask, _deferred(), _FetchTask, _Handle, _input_layers(), _needs_main_thread(), forget(), _take_layers()

### Community 37 - "Catalogue d'algorithmes"
Cohesion: 0.09
Nodes (15): AlgorithmSpec, get_spec(), is_allowed(), _matches(), search_algorithms(), normalize(), to_ascii(), list_algorithms() (+7 more)

### Community 38 - "test_landcover_task_finished.py"
Cohesion: 0.10
Nodes (19): isolated_guard(), make_task(), _obia_job(), tool(), patched(), Recorder, spin(), step() (+11 more)

### Community 39 - "core/landcover_quality.py"
Cohesion: 0.18
Nodes (9): confusion_metrics(), group_of(), test_cas_limites(), test_desaccords_de_pontius(), test_group_of(), test_matrice_calculee_a_la_main(), test_pontius_cas_purs_et_vide(), test_pontius_somme_egale_au_desaccord() (+1 more)

### Community 40 - "landcover_cleanup.py"
Cohesion: 0.13
Nodes (14): OutputRun, select_runs(), _delete_run(), _layer_sources(), list_landcover_outputs(), _mb(), _purge_details(), purge_landcover_outputs() (+6 more)

### Community 41 - "Historique des styles"
Cohesion: 0.16
Nodes (6): StyleHistory, StyleSnapshot, test_history_derniere_couche(), test_history_ignore_xml_vide(), test_history_profondeur_limitee(), test_history_push_pop()

### Community 42 - "persist.py"
Cohesion: 0.12
Nodes (25): _authority(), _load_features(), persist_delineation(), _snapshot(), _write_units(), _check(), _dataset(), _diagnostics() (+17 more)

### Community 43 - "HABREF"
Cohesion: 0.17
Nodes (10): correspond(), Habitat, _index(), load_correspondences(), load_typology(), match_habitats(), test_correspondances(), test_load_typology_filtre_la_typologie() (+2 more)

### Community 44 - "Tests de style"
Cohesion: 0.11
Nodes (22): build_categories(), _lookup(), normalize_geometry(), _number(), validate_labels(), validate_symbol(), test_build_categories_couleurs_automatiques(), test_build_categories_couleurs_imposees() (+14 more)

### Community 45 - "core/stakes.py"
Cohesion: 0.09
Nodes (21): build_table(), compare_variants(), direct_label(), ring_labels(), stake_weight(), Criterion, level_for(), level_number() (+13 more)

### Community 46 - "ErrorCode"
Cohesion: 0.07
Nodes (41): describe_summary(), ErrorCode, begin_edit(), field_type_name(), geometry_from_wkt(), get_vector_layer(), is_shapefile(), layer_field_types() (+33 more)

### Community 47 - "Schéma des paramètres"
Cohesion: 0.19
Nodes (9): _check(), object_schema(), _type_ok(), validate_params(), test_defaults_applied(), test_integer_float_coerced(), test_invalid(), test_items_enum() (+1 more)

### Community 48 - "logging"
Cohesion: 0.33
Nodes (3): QgsLogHandler, setup_logging(), teardown_logging()

### Community 49 - "landcover_outputs.py"
Cohesion: 0.17
Nodes (10): children_first(), describe(), _is_link(), layers_inside(), _parents(), refusal(), _resolved(), _run() (+2 more)

### Community 50 - "_rewrite"
Cohesion: 0.16
Nodes (19): _analysis_outside_validity(), _implicit_mask(), _other_crs(), _read_bands(), _rewrite(), _rgb_mask_differs(), _rgb_without_photometric(), _set_pixel() (+11 more)

### Community 51 - "Tests zonage"
Cohesion: 0.12
Nodes (10): bbox_covers(), getfeature_url(), service_label(), should_replace_cache(), status(), test_bbox_rules(), test_getfeature_url_first_page_has_no_startindex(), test_getfeature_url_pagination_and_cql() (+2 more)

### Community 52 - "test_prepare_landcover_tool.py"
Cohesion: 0.14
Nodes (35): abort_test_process(), environment(), final_response(), done(), make_geotiff(), params(), patched(), _plain() (+27 more)

### Community 53 - "LandcoverControl"
Cohesion: 0.13
Nodes (13): landcover_control(), LandcoverControl, test_annulation_reconnue_par_les_jobs(), test_callback_failure_is_not_hidden(), test_cancellation_before_callback(), test_cancellation_check_failure_is_not_hidden(), test_cancellation_requested_during_callback(), progress() (+5 more)

### Community 54 - "Feuille de route"
Cohesion: 0.13
Nodes (13): Feuille de route Cynogis, Jalons, Phase 0 : Outillage du developpement, Phase 4 : Specificites de Mayotte (Chido, Fani Maore, cadastre), Phase 5 : Modules metier (EEE, ERC, FRAGSTATS, habitats), Phase 0 : Outillage du développement (prérequis), Phase 1 : Fiabilité des calculs de surface (priorité critique), Phase 2 : Robustesse réglementaire (pré-diagnostic) (+5 more)

### Community 55 - "test_landcover_guard.py"
Cohesion: 0.19
Nodes (16): expect_busy(), in_thread(), is_free(), isolated_property(), patched(), step(), test_executor_addtask_refusal_releases_guard(), test_executor_constructor_failure_releases_guard() (+8 more)

### Community 56 - "test_evaluate_landcover_tool.py"
Cohesion: 0.40
Nodes (7): layers(), _run(), _square(), test_matrice_et_accord(), test_niveau_code_et_desaccord(), test_reference_avec_recouvrements_signalee(), test_reference_hors_nomenclature_refusee()

### Community 57 - "test_landcover_segment.py"
Cohesion: 0.09
Nodes (37): _masked_gaussian(), _positive_float(), segment_rgb(), SlicConfig, assert_contract(), forbidden_slic(), irregular_mask_with_hole(), raises() (+29 more)

### Community 58 - "Dispatcher"
Cohesion: 0.09
Nodes (9): PermissionPolicy, spec_of(), ToolRegistry, ToolSpec, ProcessingExecutor, Env, Env, Env (+1 more)

### Community 59 - "tasks.py"
Cohesion: 0.18
Nodes (4): acquire_landcover_guard(), release(), _application(), test_busy_pendant_un_traitement_obia_mais_liste_possible()

### Community 60 - "run_cleanup_steps"
Cohesion: 0.11
Nodes (6): run_cleanup_steps(), test_cleanup_accepts_empty_sequence(), test_cleanup_collects_multiple_errors(), test_cleanup_continues_after_failure(), test_cleanup_does_not_swallow_process_interruptions(), test_cleanup_executes_every_step_in_order()

### Community 61 - "test_landcover_delineate.py"
Cohesion: 0.12
Nodes (23): _band(), _delineate(), _fields(), Recorder, test_double_echec_de_vectorisation_nettoie(), test_double_unite_morcelee_refusee(), test_real_annulation_a_chaque_checkpoint(), test_real_caracteristiques_annulation() (+15 more)

### Community 62 - "test_landcover_merge.py"
Cohesion: 0.27
Nodes (10): _merge(), _tables(), test_arete_inconnue_refusee(), test_egalite_de_couleur_frontiere_la_plus_longue(), test_ilot_isole_conserve(), test_independance_de_l_ordre(), test_moyenne_ponderee_apres_fusion(), test_sans_fusion() (+2 more)

### Community 63 - "fetch_wfs_layer"
Cohesion: 0.18
Nodes (6): for_territory(), fetch_wfs_layer(), _is_cancel(), regulatory_prescan(), _wfs_features(), test_par_territoire()

### Community 64 - "contrast_ratio"
Cohesion: 0.22
Nodes (5): contrast_ratio(), readable_text_color(), relative_luminance(), test_contraste_extremes(), test_readable_text_color()

### Community 65 - "_finish_detached_job"
Cohesion: 0.22
Nodes (9): DetachedJobOutcome, _detail_text(), _finish_detached_job(), test_outcome_annulation_tardive_conserve_le_repertoire(), test_outcome_details_de_l_erreur_principale_prioritaires(), test_outcome_n_extrait_jamais_un_chemin_du_message(), test_outcome_rejette_les_chemins_non_textuels(), test_outcome_repli_sur_le_resultat() (+1 more)

### Community 66 - "run_now"
Cohesion: 0.28
Nodes (6): Pause, run_now(), test_pacer_ne_cede_qu_apres_l_intervalle(), test_run_now(), algo(), steps()

### Community 67 - "describe"
Cohesion: 0.22
Nodes (6): describe(), describe_groups(), test_describe_basic(), test_describe_empty_and_single(), test_groups_sorted_by_sum(), test_to_float()

### Community 68 - "jobs.py"
Cohesion: 0.06
Nodes (21): _absolute_paths(), DelineateLandcover, ExtractLandcoverFeatures, SegmentLandcover, DelineationConfig, _validate_number(), unit_ndvi_means(), _build_segmentation_step() (+13 more)

### Community 69 - "test_dispatcher.py"
Cohesion: 0.24
Nodes (14): crash(), double(), make(), metier(), _req(), supprimer(), test_confirmation_refusing_with_tool_error_keeps_its_code(), confirm() (+6 more)

### Community 70 - "dataclasses"
Cohesion: 0.19
Nodes (8): Box, layout_boxes(), page_size(), _build(), _label(), _north_arrow(), test_formats(), test_zones_dans_la_page_sans_chevauchement()

### Community 71 - "test_connection.py"
Cohesion: 0.18
Nodes (11): conn_file(), _deny_unlink(), test_invalid_json_ignored_by_default(), test_invalid_json_raises_in_strict_mode(), test_missing_file_is_accepted(), test_other_instance_file_is_kept(), test_permission_error_on_delete_is_silent_by_default(), test_permission_error_on_delete_raises_in_strict_mode() (+3 more)

### Community 72 - "app.py"
Cohesion: 0.15
Nodes (9): call_tool(), _cancel_and_observe(), _fetch_specs(), list_tools(), _progress_token(), run(), _to_tool(), _wait_job() (+1 more)

### Community 74 - "Guide d'installation"
Cohesion: 0.22
Nodes (10): scripts/build_plugin.py --bump --repo, Variable CYNOGIS_REFERENTIALS_DIR, cynogis-server.exe, Guide d'installation Cynogis (poste entreprise), Branchement du client MCP (Claude Code, Claude Desktop, Codex), Partage réseau \\SERVEUR\Cynogis (plugins, serveur, referentials), Dépôt QGIS privé (plugins.xml), Tableau de dépannage (QGIS_UNAVAILABLE, BUSY, UNKNOWN…) (+2 more)

### Community 75 - "plugin_env"
Cohesion: 0.23
Nodes (15): critical(), fake_remove(), fake_write(), plugin_env(), pushes(), raises(), test_plugin_no_new_bridge_while_previous_cleanup_fails(), test_plugin_normal_stop_notifies_once() (+7 more)

### Community 76 - "Règles métier réglementaires"
Cohesion: 0.22
Nodes (5): 2.1 Fichier de configuration des seuils, 2.3 Exclure Natura 2000, 2.4/2.5 Zonages Reunion et Mayotte, 2.6 Pre-diagnostic 100 % deterministe, Phase 2 : Robustesse reglementaire (pre-diagnostic)

### Community 77 - "core/landscape.py"
Cohesion: 0.08
Nodes (22): apply_mapping(), classes_for(), LandscapeClass, merge_nomenclature(), ndvi_deviation(), ndvi_range(), register(), score_match() (+14 more)

### Community 78 - "tools/project_audit.py"
Cohesion: 0.04
Nodes (44): unique_field_name(), looks_like_mojibake(), detect_territory(), Territory, _overview_extent(), clean_number(), crs_from_text(), crs_info() (+36 more)

### Community 79 - "pytest"
Cohesion: 0.08
Nodes (36): aoi_window(), resampling_factor(), resolve_output_parent(), validate_rgb_bands(), test_decorator_checks(), _alias(), test_doctests_des_caracteristiques_d_objets(), root() (+28 more)

### Community 80 - "find_source_file"
Cohesion: 0.16
Nodes (7): find_source_file(), referentials_directory(), list_reference_sources(), _open(), test_fichier_cirad_sous_son_nom_d_origine(), test_find_source_file(), test_find_source_file_dossier_absent()

### Community 81 - "Règles d'architecture"
Cohesion: 0.33
Nodes (4): Bridge protocol v1 (JSON-lines + token), ~/.cynogis/connection.json discovery file, Cynogis (CLAUDE.md working rules), ~/.cynogis/tools_cache.json catalogue cache

### Community 82 - "test_referentials.py"
Cohesion: 0.09
Nodes (23): check_rules(), _covers(), is_agricultural(), map_cirad(), map_feature(), map_ocsge(), _segments(), Source (+15 more)

### Community 83 - "Adding a tool (@tool decorator, Param, docstring)"
Cohesion: 0.40
Nodes (4): Adding a tool (@tool decorator, Param, docstring), Edit buffer + core/edits.py JOURNAL, core/jobs.py::note warnings from shared helpers, Territory CRS: Reunion EPSG:2975, Mayotte EPSG:4471

### Community 84 - "prepare_expression"
Cohesion: 0.29
Nodes (3): expression_context(), prepare_expression(), export_table()

### Community 85 - "math"
Cohesion: 0.10
Nodes (25): correlate(), correlation_pairs(), correlation_pvalue(), describe_categorical(), describe_full(), interpret_shape(), kurtosis(), linear_fit() (+17 more)

### Community 86 - "_sources"
Cohesion: 0.19
Nodes (6): _bbox_wgs84(), _cached_source(), _local_source(), _only_fields(), Source, _sources()

### Community 87 - "test_landcover_trace.py"
Cohesion: 0.40
Nodes (3): test_acquisition_date_accepted(), test_acquisition_date_refused(), test_fingerprint_sha256_then_size_mtime_above_limit()

### Community 99 - "protocol.py"
Cohesion: 0.21
Nodes (9): decode_request(), _protocol_error(), Request, done(), _line(), test_decode_invalid(), test_decode_valid(), test_missing_token_is_unauthorized() (+1 more)

### Community 100 - "test_destroy_confirmation.py"
Cohesion: 0.14
Nodes (9): env(), call(), FakeTimer, state(), test_couche_inconnue_refusee_avant_la_fenetre(), test_provider_en_erreur_quelconque_n_empeche_pas_la_confirmation(), test_provider_sain_ouvre_la_confirmation_et_refus_donne_permission_denied(), test_tool_error_du_provider_refuse_avant_la_fenetre() (+1 more)

### Community 101 - "Phase 1 : Fiabilite des calculs de surface"
Cohesion: 0.29
Nodes (7): 1.1 Tests de surfaces de reference (2975 / 4471), 1.2 Interdire les surfaces en EPSG:4326, 1.4 Surface projetee / surface 3D (MNT), 1.5 Gestion des doubles comptes, 1.6 Validation des geometries en entree, Phase 1 : Fiabilite des calculs de surface, Phase 6 : Donnees de reference locales (MNT, DEAL/PEIGEO, Borbonica)

### Community 102 - "check_surfaces.py"
Cohesion: 0.18
Nodes (6): check_dissolved(), check_site(), check_surface_3d(), square(), synthetic_dem(), utm_scale()

### Community 103 - "Security rules (no bypass, no overwrite, no sensitive species/cadastral data)"
Cohesion: 0.33
Nodes (4): Job response and polling (get_job_status / cancel_job), Permission levels READ / CREATE / MODIFY / DESTROY, run_to_project / save_to_project output pipeline, 3.4 Audit des garde-fous

### Community 104 - "Phase 3 : Tracabilite et confidentialite"
Cohesion: 0.50
Nodes (4): 1.3 Methode plane ou ellipsoidale documentee, 3.1 Encart de tracabilite automatique, 3.2/3.3 Donnees sensibles et filtrage RGPD, Phase 3 : Tracabilite et confidentialite

### Community 105 - "BridgeError"
Cohesion: 0.18
Nodes (8): main(), BridgeError, QgisBridgeClient, FakeClient, test_client_reponse_illisible(), scenario(), test_wait_job_delai_depasse(), test_wait_job_interroge_jusqu_au_resultat()

### Community 107 - "regulatory_prescan"
Cohesion: 0.29
Nodes (5): cache_matches(), cache_meta(), _inpn(), Zoning, test_cache_meta_roundtrip_and_matching()

### Community 108 - "ToolError"
Cohesion: 0.04
Nodes (59): ToolResult, ToolError, clean_name(), unique_path(), export_atlas_pdf(), _from_template(), add_to_memory(), get_layer() (+51 more)

### Community 109 - "Recorder"
Cohesion: 0.14
Nodes (6): Recorder, test_double_annulation_tardive_apres_99(), test_double_slic_annule_puis_echoue(), test_double_slic_demande_l_annulation(), test_real_annulation_a_99_supprime_le_temporaire(), test_real_controle_sequence_exacte()

### Community 110 - "BridgeServer"
Cohesion: 0.13
Nodes (5): Response, BridgeServer, Dispatcher, finish(), render_notes()

### Community 111 - "simplify_landcover"
Cohesion: 0.15
Nodes (7): _created(), _noded_copy(), _pixel_size(), _read_units(), simplify_landcover(), _validate(), _write_sidecar()

### Community 114 - "_status"
Cohesion: 0.26
Nodes (11): _detached(), _outcome(), finisher(), _status(), test_i1_diagnostic_avec_statut_inattendu(), test_i1_echec_jamais_declasse_ni_code_inconnu_rejete(), test_i1_erreur_technique_apres_detachement(), test_i1_interrogations_repetees_stables() (+3 more)

### Community 115 - "_segmentation_manager"
Cohesion: 0.15
Nodes (15): _segment_step(), _segmentation_manager(), generator(), test_i1_reponse_finale_inconnue(), test_segment_annulation_attend_le_callback_et_reste_idempotente(), test_segment_annulation_depuis_qgis_sans_demande(), test_segment_annulation_tardive_conserve_la_sortie(), test_segment_detachee_erreur_technique_reste_un_echec() (+7 more)

### Community 117 - "core/terrain.py"
Cohesion: 0.06
Nodes (28): altitude_band(), aspect_sector(), degrees_to_percent(), distribution(), parse_bands(), percent_to_degrees(), reclass_table(), slope_class() (+20 more)

### Community 118 - "render_map"
Cohesion: 0.18
Nodes (3): render_map(), _overview_map(), _project_facts()

### Community 120 - "Zoning"
Cohesion: 0.19
Nodes (7): cache_paths(), cache_root(), read_cache_meta(), _write_cache(), test_cache_root_env_override(), test_freshness(), test_read_cache_meta_rejects_bad_files()

### Community 121 - "_Sampler"
Cohesion: 0.21
Nodes (4): _cut(), _Sampler, _segment(), _systematic()

### Community 122 - "audit.py"
Cohesion: 0.31
Nodes (5): AuditLog, _truncate(), test_destroy_params_never_truncated(), test_long_params_truncated(), test_writes_jsonl_and_filters()

### Community 123 - "get_palette"
Cohesion: 0.22
Nodes (6): all_palettes(), get_palette(), load_user_palettes(), test_get_palette_etiree(), test_get_palette_inconnue(), test_load_user_palettes_ignore_les_erreurs()

### Community 124 - "_build_preparation_step"
Cohesion: 0.18
Nodes (6): _build_preparation_step(), _inspect_landcover_inputs(), _output_parent(), _read_aoi_geometry(), _reject(), _segmentation_directory()

### Community 126 - "make_confirmer"
Cohesion: 0.25
Nodes (4): build_details(), make_confirmer(), confirm(), approve()

### Community 127 - "os"
Cohesion: 0.16
Nodes (23): scan_runs(), _chain(), _junction(), _make(), root(), _select(), test_age_and_ids_combine_with_and(), test_bad_older_than_days_is_refused() (+15 more)

### Community 130 - "Provenance"
Cohesion: 0.16
Nodes (10): age_days(), describe_sources(), freshness(), prescan_sections(), Provenance, provenance_from_data(), test_age_never_negative_and_tolerates_garbage(), test_describe_multiple_sources_and_missing() (+2 more)

### Community 133 - "build_obia_calibration_fixture.py"
Cohesion: 0.13
Nodes (7): unit_features(), merge_segments(), MergeResult, main(), rules_sha256(), unit_rows(), test_caracteristiques_d_unite()

### Community 134 - "check_geometries"
Cohesion: 0.29
Nodes (3): check_geometries(), _error_kind(), geometry_report()

### Community 137 - "json"
Cohesion: 0.13
Nodes (19): check_python(), ensure_venv(), has_native_stubs(), install_stubs(), _is_link(), link_plugin(), load_env(), main() (+11 more)

### Community 138 - "test_landcover_persist.py"
Cohesion: 0.06
Nodes (45): _altered_reread(), _edit_manifest(), _failing_close(), _failing_replace(), _failing_write(), _islands_mask(), _keep(), _kernel() (+37 more)

### Community 140 - "list_style_options"
Cohesion: 0.29
Nodes (4): describe_palettes(), describe_options(), list_style_options(), test_describe_options_contenu()

### Community 142 - "format_number"
Cohesion: 0.33
Nodes (4): format_number(), range_labels(), test_format_number_francais(), test_range_labels()

### Community 144 - "execute_pyqgis"
Cohesion: 0.06
Nodes (14): blocking_calls(), risky_names(), _as_generator(), _details(), execute_pyqgis(), _failure(), _fetch(), _run_algorithm() (+6 more)

### Community 146 - "assess"
Cohesion: 0.40
Nodes (3): assess(), zoning_state(), test_pre_diagnostic()

### Community 148 - "RecordingJobs"
Cohesion: 0.33
Nodes (3): RecordingJobs, test_plugin_project_signals_cancel_without_detaching(), test_plugin_unload_detaches_finishers_before_cancelling()

## Knowledge Gaps
- **40 isolated node(s):** `cynogis-server`, `metadata.txt (Cynogis Reunion-Mayotte 0.1.0)`, `1.2 Interdire les surfaces en EPSG:4326`, `1.5 Gestion des doubles comptes`, `1.6 Validation des geometries en entree` (+35 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1177 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **23 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ToolError` connect `ToolError` to `tools/webservices.py`, `common.py`, `test_delineate_landcover_tool.py`, `test_landcover_prepare.py`, `check_geometries`, `test_landcover_segmentation_task.py`, `execute_pyqgis`, `get_vector_layer`, `feature_request`, `JobManager`, `test_jobs.py`, `FakeExecutor`, `LandcoverStepTask`, `test_landcover_task_finished.py`, `landcover_cleanup.py`, `ErrorCode`, `Schéma des paramètres`, `test_prepare_landcover_tool.py`, `test_landcover_guard.py`, `test_evaluate_landcover_tool.py`, `Dispatcher`, `tasks.py`, `run_cleanup_steps`, `fetch_wfs_layer`, `_finish_detached_job`, `jobs.py`, `test_dispatcher.py`, `tools/project_audit.py`, `find_source_file`, `prepare_expression`, `_sources`, `protocol.py`, `test_destroy_confirmation.py`, `BridgeServer`, `simplify_landcover`, `test_plugin_unload_detaches_real_job_manager`, `_status`, `_segmentation_manager`, `core/terrain.py`, `render_map`, `_build_preparation_step`, `make_confirmer`?**
  _High betweenness centrality (0.092) - this node is a cross-community bridge._
- **Are the 123 inferred relationships involving `ToolError` (e.g. with `Response` and `BridgeServer`) actually correct?**
  _`ToolError` has 123 INFERRED edges - model-reasoned connections that need verification._
- **What connects `cynogis-server`, `metadata.txt (Cynogis Reunion-Mayotte 0.1.0)`, `1.2 Interdire les surfaces en EPSG:4326` to the rest of the system?**
  _40 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `BridgeError` be split into smaller, more focused modules?**
  _Cohesion score 0.13538461538461538 - nodes in this community are weakly interconnected._
- **Why does `ErrorCode` connect `ErrorCode` to `tools/webservices.py`, `common.py`, `test_delineate_landcover_tool.py`, `test_landcover_prepare.py`, `check_geometries`, `test_landcover_segmentation_task.py`, `execute_pyqgis`, `get_vector_layer`, `feature_request`, `JobManager`, `test_jobs.py`, `FakeExecutor`, `LandcoverStepTask`, `test_landcover_task_finished.py`, `landcover_cleanup.py`, `Schéma des paramètres`, `test_prepare_landcover_tool.py`, `test_landcover_guard.py`, `Dispatcher`, `tasks.py`, `run_cleanup_steps`, `fetch_wfs_layer`, `_finish_detached_job`, `jobs.py`, `test_dispatcher.py`, `tools/project_audit.py`, `find_source_file`, `prepare_expression`, `_sources`, `protocol.py`, `test_destroy_confirmation.py`, `ToolError`, `BridgeServer`, `simplify_landcover`, `test_plugin_unload_detaches_real_job_manager`, `_status`, `_segmentation_manager`, `core/terrain.py`, `render_map`, `_build_preparation_step`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Are the 183 inferred relationships involving `ErrorCode` (e.g. with `decode_request()` and `_protocol_error()`) actually correct?**
  _`ErrorCode` has 183 INFERRED edges - model-reasoned connections that need verification._
- **Should `tools/webservices.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05630834086118639 - nodes in this community are weakly interconnected._