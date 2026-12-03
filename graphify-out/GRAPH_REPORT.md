# Graph Report - cynogis  (2026-11-27)

## Corpus Check
- 177 files · ~151,223 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 3)

## Summary
- 3279 nodes · 9700 edges · 149 communities (115 shown, 34 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 1001 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `2b5f4537`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- BridgeError
- tools/webservices.py
- report.py
- common.py
- test_segment_landcover_tool.py
- test_landcover_prepare.py
- require_field
- Métriques paysagères
- Documentation projet
- landcover_execution.py
- test_persist_features.py
- test_landcover_segmentation_task.py
- numpy
- shapefile.py
- Coefficients de surface
- colors.py
- CynogisPlugin
- Rule
- check_surfaces.py
- feature_request
- JobManager
- test_jobs.py
- collections_abc
- Dispatcher
- test_project_audit.py
- Journal d'édition
- test_dispatcher.py
- AlgCall
- compute_breaks
- test_bridge_lifecycle.py
- json
- test_object_features.py
- tasks.py
- re
- Résolution des recouvrements
- allocate
- ProcessingExecutor
- Catalogue d'algorithmes
- test_landcover_task_finished.py
- Distances
- calculate_field
- Historique des styles
- persist.py
- HABREF
- Tests de style
- core/stakes.py
- core/zoning.py
- Schéma des paramètres
- logging
- test_detached_landcover_task.py
- test_fields.py
- Tests zonage
- test_prepare_landcover_tool.py
- PreparationControl
- Feuille de route
- test_landcover_guard.py
- select_ids
- test_landcover_segment.py
- ToolRegistry
- ToolError
- run_cleanup_steps
- test_landcover_delineate.py
- test_landcover_merge.py
- editing.py
- test_naming.py
- jobs.py
- PreparationConfig
- json
- landcover_step_tasks.py
- check_geometries
- dataclasses
- test_connection.py
- app.py
- CatalogClient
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
- _prepare
- math
- _sources
- Env
- Commandes de dev
- make_confirmer
- Métadonnées plugin
- Liste blanche algorithmes
- Débogage
- Fin de tâche graphify
- Venv vs Python QGIS
- Compatibilité Qt
- Fichiers locaux
- cynogis-server
- tools/project_audit.py
- Phase 1 : Fiabilite des calculs de surface
- elevation_sample
- Security rules (no bypass, no overwrite, no sensitive species/cadastral data)
- Phase 3 : Tracabilite et confidentialite
- BridgeError
- install.ps1
- regulatory_prescan
- styling.py
- Recorder
- _Sampler
- _closer_parts
- Iface
- test_stats.py
- _status
- _segmentation_manager
- BridgeServer
- core/terrain.py
- _only_fields
- prepare_expression
- Zoning
- test_terrain.py
- run_to_project
- _rewrite
- numpy
- RefusingTaskManager
- risky_names
- list_style_options
- _summary
- FakeBridgeServer
- Provenance
- contrast_ratio
- get_palette
- test_landcover_delineation.py
- Executor
- FakeSocket
- TaskExecutor
- pathlib
- test_landcover_persist.py
- Env
- percent_to_degrees
- RecordingJobs
- altitude_band
- _validate_number
- _as_generator
- unit_ndvi_means
- _alias
- test_plugin_unload_detaches_real_job_manager
- _failing_close

## God Nodes (most connected - your core abstractions)
1. `ToolError` - 241 edges
2. `ErrorCode` - 219 edges
3. `ToolResult` - 114 edges
4. `get_vector_layer()` - 103 edges
5. `feature_request()` - 73 edges
6. `geometry_kind()` - 60 edges
7. `Level` - 57 edges
8. `require_field()` - 56 edges
9. `distance_area()` - 53 edges
10. `to_json_value()` - 52 edges

## Surprising Connections (you probably didn't know these)
- `test_response_encode_job_id()` --uses--> `Response`  [INFERRED]
  tests/unit/test_jobs.py → plugin/cynogis/bridge/protocol.py
- `test_config_bornes_acceptees()` --uses--> `DelineationConfig`  [INFERRED]
  tests/unit/test_landcover_delineation.py → plugin/cynogis/core/landcover.py
- `test_describe_empty_and_single()` --calls--> `describe()`  [INFERRED]
  tests/unit/test_stats.py → plugin/cynogis/core/stats.py
- `test_history_pop_vide()` --uses--> `StyleHistory`  [INFERRED]
  tests/unit/test_style.py → plugin/cynogis/core/stylehistory.py
- `test_diagnostics_une_seule_graine()` --uses--> `SlicConfig`  [INFERRED]
  tests/integration/test_landcover_persist.py → plugin/cynogis/landcover_processing/segment.py

## Import Cycles
- 3-file cycle: `plugin/cynogis/__init__.py -> plugin/cynogis/plugin.py -> plugin/cynogis/tools/system.py -> plugin/cynogis/__init__.py`

## Hyperedges (group relationships)
- **Déploiement d'un poste (partage, plugin, serveur, client MCP)** — installation_network_share, installation_private_qgis_repo, installation_uv_tool_install, installation_cynogis_server_exe, installation_mcp_client_setup, installation_verification_ping [EXTRACTED 1.00]
- **Chaîne d'exécution d'un appel MCP** — raport_serveur_mcp_generique, raport_pont_tcp_jsonlines, raport_flux_appel_simple, raport_flux_traitement_long_job, raport_outils_internes [EXTRACTED 1.00]
- **Garde-fous de sécurité Cynogis** — raport_niveaux_permission, raport_confirmation_humaine_destroy, raport_liste_blanche_algorithmes, raport_sorties_jamais_ecrasees, raport_journal_audit, raport_journal_edition, raport_confidentialite_champs_sensibles [EXTRACTED 1.00]
- **Non-negotiable regulatory business rules** — claude_territory_crs, claude_area_measurement_rule, claude_surface_3d_rule, claude_natura2000_exclusion, claude_regulatory_thresholds_config, claude_deterministic_prediagnostic [EXTRACTED 1.00]
- **Regles metier codifiees par la phase 2** — claude_natura2000_exclusion, claude_deterministic_prediagnostic, docs_roadmap_phase2_reglementaire [INFERRED 0.85]
- **Règles métier sur les surfaces et le pré-diagnostic** — raport_surfaces_ellipsoidales, raport_fusion_avant_somme, raport_surface_3d, raport_regulatory_prescan, raport_territoires_reunion_mayotte, raport_natura_2000_exclu [INFERRED 0.85]
- **Fiabilite des surfaces (regles, roadmap 1.1-1.3, helpers)** — docs_roadmap_1_1_reference_tests, docs_roadmap_1_2_forbid_4326, docs_roadmap_1_3_surface_method, plugin_cynogis_tools_common_area_m2, plugin_cynogis_tools_common_area_method [INFERRED 0.95]

## Communities (149 total, 34 thin omitted)

### Community 0 - "BridgeError"
Cohesion: 0.14
Nodes (18): BridgeResult, FakeClient, test_wait_job_annule_dans_qgis(), scenario(), test_wait_job_delai_depasse(), test_wait_job_interroge_jusqu_au_resultat(), install_client(), ScriptedClient (+10 more)

### Community 1 - "tools/webservices.py"
Cohesion: 0.05
Nodes (49): Fetch, is_natura2000_layer(), capabilities_url(), catalog(), check_url(), _child_text(), _children_text(), choose_crs() (+41 more)

### Community 2 - "report.py"
Cohesion: 0.10
Nodes (20): build_html(), build_markdown(), _escape_cell(), _image_src(), normalize_sections(), normalize_table(), table_to_rows(), sections() (+12 more)

### Community 3 - "common.py"
Cohesion: 0.11
Nodes (13): Level, tool(), decorator(), Param, detect_territory(), mentions_natura2000(), Territory, Cynogis Plugin Icon (icon.svg) (+5 more)

### Community 4 - "test_segment_landcover_tool.py"
Cohesion: 0.13
Nodes (33): _run(), _segmentation(), test_prevalidation_sans_tache(), test_real_chaine_complete_jusqu_a_la_couche(), test_task_annulation_des_caracteristiques(), abort_test_process(), controlled_engine(), environment() (+25 more)

### Community 5 - "test_landcover_prepare.py"
Cohesion: 0.12
Nodes (31): _crs(), _read(), _rectangle(), _rgbi(), _run(), sample(), test_already_cancelled_preparation_creates_no_output(), test_cancellation_cleans_own_outputs() (+23 more)

### Community 6 - "require_field"
Cohesion: 0.07
Nodes (27): describe(), convert_area(), convert_length(), compute_coefficients(), _geometries(), landscape_metrics(), _load_zones(), _polygon_layer() (+19 more)

### Community 7 - "Métriques paysagères"
Cohesion: 0.06
Nodes (34): circularity(), division_index(), dominance(), edge_density(), effective_mesh_size(), elongation(), fractal_dimension(), interpret_metrics() (+26 more)

### Community 8 - "Documentation projet"
Cohesion: 0.05
Nodes (49): Alignement de version (0.1.0, build_plugin --bump, test_version), Architecture deux processus (serveur MCP + plugin QGIS via pont TCP), Catalogue des outils (105 + 4 internes), Catalogue d'outils relayé et cache tools_cache.json, Compatibilité QGIS 3.38+ (Qt5) et 4.x (Qt6) via compat.py, Confidentialité : masquage des champs sensibles (privacy.py), Confirmation humaine DESTROY (register_detail_provider), ~/.cynogis/connection.json (découverte du pont) (+41 more)

### Community 9 - "landcover_execution.py"
Cohesion: 0.13
Nodes (10): DelineationCancelledError, DelineationControl, FeatureExtractionCancelledError, FeatureExtractionControl, _check_tables(), _directory(), persist_object_features(), _save_table() (+2 more)

### Community 10 - "test_persist_features.py"
Cohesion: 0.13
Nodes (16): _altered_reread(), _failing_replace(), _input_mutation(), _keep(), _load(), _rehash_segments(), _run(), _second_write() (+8 more)

### Community 11 - "test_landcover_segmentation_task.py"
Cohesion: 0.10
Nodes (40): _abort(), _aoi_wkb(), _blocking(), controlled_until_cancelled(), expect_busy(), guard_free(), isolated(), make_dispatcher() (+32 more)

### Community 12 - "numpy"
Cohesion: 0.13
Nodes (16): aoi_window(), validate_nir_band(), validate_rgb_bands(), _aoi_geometry(), _aoi_mask(), _check(), _dataset(), _json_number() (+8 more)

### Community 13 - "shapefile.py"
Cohesion: 0.10
Nodes (17): truncate_field_names(), companion_paths(), export_plan(), looks_like_mojibake(), sidecar_messages(), sidecar_report(), SidecarReport, size_messages() (+9 more)

### Community 14 - "Coefficients de surface"
Cohesion: 0.08
Nodes (27): CoefficientSpec, compute_all(), coverage_ratio(), density(), floor_area_ratio(), footprint_ratio(), interpret(), _key() (+19 more)

### Community 15 - "colors.py"
Cohesion: 0.12
Nodes (15): darken(), interpolate_ramp(), lighten(), mix(), parse_color(), to_hex(), to_rgba_string(), test_interpolate_ramp_extremites_conservees() (+7 more)

### Community 18 - "check_surfaces.py"
Cohesion: 0.18
Nodes (6): check_dissolved(), check_site(), check_surface_3d(), square(), synthetic_dem(), utm_scale()

### Community 19 - "feature_request"
Cohesion: 0.05
Nodes (53): build_table(), Pacer, get_class(), needs_priority_field(), add_to_memory(), area_m2(), area_method(), distance_area() (+45 more)

### Community 20 - "JobManager"
Cohesion: 0.13
Nodes (6): collecting(), Job, JobManager, render_notes(), test_jobmanager_double_finalization_error_fails_job(), test_cancel_all_continues_after_one_job_fails()

### Community 21 - "test_jobs.py"
Cohesion: 0.08
Nodes (50): PreparationCancelledError, _audited(), boucle(), calcul(), effacer(), erreur_avant(), lecture(), make() (+42 more)

### Community 22 - "collections_abc"
Cohesion: 0.11
Nodes (12): distinct_colors(), validate_colors(), with_alpha(), landscape_palette(), register_palette(), resolve_colors(), validate_palette(), test_distinct_colors_sans_doublon() (+4 more)

### Community 23 - "Dispatcher"
Cohesion: 0.18
Nodes (4): Request, Response, Dispatcher, finish()

### Community 24 - "test_project_audit.py"
Cohesion: 0.18
Nodes (19): audit(), duplicate_name_findings(), _finding(), layer_findings(), add(), project_findings(), _yes_no(), severities() (+11 more)

### Community 25 - "Journal d'édition"
Cohesion: 0.11
Nodes (10): check_batch_size(), EditEntry, EditJournal, journal(), test_check_batch_size(), test_clear_cible(), test_count_for_operations(), test_describe_summary_lisible() (+2 more)

### Community 26 - "test_dispatcher.py"
Cohesion: 0.24
Nodes (13): crash(), double(), make(), metier(), _req(), supprimer(), test_decorator_checks(), test_destroy_with_confirmation() (+5 more)

### Community 27 - "AlgCall"
Cohesion: 0.11
Nodes (15): AlgCall, note(), FakeExecutor, job_invalide(), mesure_invalide(), _spy_manager(), generator(), test_apres_detachement_le_finisseur_n_est_plus_appele() (+7 more)

### Community 28 - "compute_breaks"
Cohesion: 0.11
Nodes (24): clean_values(), compute_breaks(), _dedupe(), equal_interval(), format_number(), natural_breaks(), pretty_breaks(), quantile_breaks() (+16 more)

### Community 29 - "test_bridge_lifecycle.py"
Cohesion: 0.23
Nodes (12): FakeDispatcher, FakeListener, make_bridge(), patched(), request_line(), spin(), test_bridge_no_dispatch_after_stop_request(), test_bridge_socket_failure_does_not_block_others_and_is_retained() (+4 more)

### Community 30 - "json"
Cohesion: 0.27
Nodes (5): AuditLog, _truncate(), test_destroy_params_never_truncated(), test_long_params_truncated(), test_writes_jsonl_and_filters()

### Community 31 - "test_object_features.py"
Cohesion: 0.10
Nodes (35): _adjacency(), extract_object_features(), ObjectFeatures, _pixel_area(), assert_invariants(), assert_matches_oracle(), _FloatSubclass, _IntSubclass (+27 more)

### Community 32 - "tasks.py"
Cohesion: 0.11
Nodes (6): acquire_landcover_guard(), release(), _application(), _input_layers(), _needs_main_thread(), _take_layers()

### Community 33 - "re"
Cohesion: 0.06
Nodes (28): column_key(), parse_count(), parse_date(), parse_number(), read_csv(), standardize(), suggest_columns(), _columns() (+20 more)

### Community 34 - "Résolution des recouvrements"
Cohesion: 0.16
Nodes (14): _comparable(), half_plane_corners(), rank_records(), summarize_resolution(), records(), test_egalite_stable(), test_half_plane_centres_confondus(), test_half_plane_contient_le_milieu_cote_a() (+6 more)

### Community 35 - "allocate"
Cohesion: 0.25
Nodes (6): allocate(), unit_id(), test_allocation_egale_et_strate_vide(), test_allocation_impossible(), test_allocation_proportionnelle(), test_unit_id()

### Community 36 - "ProcessingExecutor"
Cohesion: 0.13
Nodes (5): LandcoverPreparationTask, _FetchTask, _Handle, ProcessingExecutor, forget()

### Community 37 - "Catalogue d'algorithmes"
Cohesion: 0.13
Nodes (11): AlgorithmSpec, get_spec(), is_allowed(), _matches(), search_algorithms(), normalize(), list_algorithms(), test_liste_blanche() (+3 more)

### Community 38 - "test_landcover_task_finished.py"
Cohesion: 0.13
Nodes (16): isolated_guard(), make_task(), _obia_job(), tool(), patched(), Recorder, spin(), step() (+8 more)

### Community 39 - "Distances"
Cohesion: 0.14
Nodes (12): distance_matrix(), nearest(), _order_key(), ordered_ring(), setback_status(), test_distance_matrix_cases_absentes(), test_nearest_egalite_reproductible(), test_nearest_k_et_distance_max() (+4 more)

### Community 40 - "calculate_field"
Cohesion: 0.14
Nodes (12): begin_edit(), field_type_name(), layer_field_types(), refresh_layer(), add_features(), calculate_field(), _check_count(), delete_features() (+4 more)

### Community 41 - "Historique des styles"
Cohesion: 0.16
Nodes (6): StyleHistory, StyleSnapshot, test_history_derniere_couche(), test_history_ignore_xml_vide(), test_history_profondeur_limitee(), test_history_push_pop()

### Community 42 - "persist.py"
Cohesion: 0.17
Nodes (18): _load_features(), persist_delineation(), _snapshot(), _write_units(), _check(), _dataset(), _diagnostics(), _fingerprints() (+10 more)

### Community 43 - "HABREF"
Cohesion: 0.17
Nodes (10): correspond(), Habitat, _index(), load_correspondences(), load_typology(), match_habitats(), test_correspondances(), test_load_typology_filtre_la_typologie() (+2 more)

### Community 44 - "Tests de style"
Cohesion: 0.11
Nodes (22): build_categories(), _lookup(), normalize_geometry(), _number(), validate_labels(), validate_symbol(), test_build_categories_couleurs_automatiques(), test_build_categories_couleurs_imposees() (+14 more)

### Community 45 - "core/stakes.py"
Cohesion: 0.10
Nodes (20): compare_variants(), direct_label(), ring_labels(), stake_weight(), Criterion, level_for(), level_number(), Override (+12 more)

### Community 46 - "core/zoning.py"
Cohesion: 0.24
Nodes (5): bbox_covers(), should_replace_cache(), status(), test_bbox_rules(), test_statut()

### Community 47 - "Schéma des paramètres"
Cohesion: 0.19
Nodes (9): _check(), object_schema(), _type_ok(), validate_params(), test_defaults_applied(), test_integer_float_coerced(), test_invalid(), test_items_enum() (+1 more)

### Community 48 - "logging"
Cohesion: 0.24
Nodes (5): QgsLogHandler, setup_logging(), teardown_logging(), run(), main()

### Community 49 - "test_detached_landcover_task.py"
Cohesion: 0.22
Nodes (17): _crs_wkt(), expect_busy_start(), guard_free(), isolated(), make_sample(), patched(), _req(), spin() (+9 more)

### Community 50 - "test_fields.py"
Cohesion: 0.10
Nodes (19): coerce_record(), coerce_value(), FieldType, _parse_date(), resolve_type(), sanitize_field_name(), to_ascii(), test_coerce_record_champ_inconnu_strict() (+11 more)

### Community 51 - "Tests zonage"
Cohesion: 0.18
Nodes (6): getfeature_url(), test_freshness(), test_getfeature_url_first_page_has_no_startindex(), test_getfeature_url_pagination_and_cql(), test_read_cache_meta_rejects_bad_files(), test_url_getfeature()

### Community 52 - "test_prepare_landcover_tool.py"
Cohesion: 0.15
Nodes (33): abort_test_process(), environment(), final_response(), done(), make_geotiff(), params(), patched(), _plain() (+25 more)

### Community 53 - "PreparationControl"
Cohesion: 0.07
Nodes (22): SegmentLandcover, PreparationControl, SegmentationCancelledError, SegmentationControl, LandcoverSegmentationTask, test_double_annulation_initiale_sans_lecture(), test_real_callback_en_erreur_apres_creation(), _DerivedControl (+14 more)

### Community 54 - "Feuille de route"
Cohesion: 0.13
Nodes (13): Feuille de route Cynogis, Jalons, Phase 0 : Outillage du developpement, Phase 4 : Specificites de Mayotte (Chido, Fani Maore, cadastre), Phase 5 : Modules metier (EEE, ERC, FRAGSTATS, habitats), Phase 0 : Outillage du développement (prérequis), Phase 1 : Fiabilité des calculs de surface (priorité critique), Phase 2 : Robustesse réglementaire (pré-diagnostic) (+5 more)

### Community 55 - "test_landcover_guard.py"
Cohesion: 0.19
Nodes (16): expect_busy(), in_thread(), is_free(), isolated_property(), patched(), step(), test_executor_addtask_refusal_releases_guard(), test_executor_constructor_failure_releases_guard() (+8 more)

### Community 56 - "select_ids"
Cohesion: 0.15
Nodes (12): select_ids(), _change_geometries(), _conform(), _delete_features_details(), _geometries(), _measure(), merge_features(), move_features() (+4 more)

### Community 57 - "test_landcover_segment.py"
Cohesion: 0.09
Nodes (37): _masked_gaussian(), _positive_float(), segment_rgb(), SlicConfig, assert_contract(), forbidden_slic(), irregular_mask_with_hole(), raises() (+29 more)

### Community 58 - "ToolRegistry"
Cohesion: 0.19
Nodes (4): PermissionPolicy, spec_of(), ToolRegistry, ToolSpec

### Community 59 - "ToolError"
Cohesion: 0.04
Nodes (40): ErrorCode, ToolError, _allowed(), run_algorithm(), _from_template(), crs_from_text(), geometry_from_wkt(), get_raster_layer() (+32 more)

### Community 60 - "run_cleanup_steps"
Cohesion: 0.12
Nodes (6): run_cleanup_steps(), test_cleanup_accepts_empty_sequence(), test_cleanup_collects_multiple_errors(), test_cleanup_continues_after_failure(), test_cleanup_does_not_swallow_process_interruptions(), test_cleanup_executes_every_step_in_order()

### Community 61 - "test_landcover_delineate.py"
Cohesion: 0.12
Nodes (23): DelineationConfig, _run_features(), _band(), _delineate(), Recorder, test_caracteristiques_controle_de_type_incorrect(), test_double_echec_de_vectorisation_nettoie(), test_double_unite_morcelee_refusee() (+15 more)

### Community 62 - "test_landcover_merge.py"
Cohesion: 0.14
Nodes (12): merge_segments(), MergeResult, _merge(), _tables(), test_arete_inconnue_refusee(), test_egalite_de_couleur_frontiere_la_plus_longue(), test_ilot_isole_conserve(), test_independance_de_l_ordre() (+4 more)

### Community 63 - "editing.py"
Cohesion: 0.15
Nodes (13): describe_summary(), is_shapefile(), add_field(), _commit_details(), _delete_field_details(), _editing_layers(), _field_limit(), get_pending_edits() (+5 more)

### Community 64 - "test_naming.py"
Cohesion: 0.50
Nodes (3): test_clean_name(), test_normalize(), test_unique_path_never_overwrites()

### Community 65 - "jobs.py"
Cohesion: 0.10
Nodes (16): _absolute_paths(), DetachedJobOutcome, _detail_text(), _finish_detached_job(), Pause, run_now(), test_outcome_annulation_tardive_conserve_le_repertoire(), test_outcome_details_de_l_erreur_principale_prioritaires() (+8 more)

### Community 66 - "PreparationConfig"
Cohesion: 0.15
Nodes (8): PrepareLandcover, PreparationConfig, _build_preparation_step(), _read_aoi_geometry(), make_obia_dispatcher(), obia(), tool(), obia_prepare_test()

### Community 67 - "json"
Cohesion: 0.06
Nodes (37): new_token(), remove_connection_file(), write_connection_file(), decode_request(), _protocol_error(), remove_and_release_connection(), build_zip(), bump_version() (+29 more)

### Community 68 - "landcover_step_tasks.py"
Cohesion: 0.19
Nodes (4): DelineateLandcover, ExtractLandcoverFeatures, LandcoverStepTask, _run_delineation()

### Community 70 - "dataclasses"
Cohesion: 0.17
Nodes (8): Box, layout_boxes(), page_size(), _build(), _label(), _north_arrow(), test_formats(), test_zones_dans_la_page_sans_chevauchement()

### Community 71 - "test_connection.py"
Cohesion: 0.18
Nodes (11): conn_file(), _deny_unlink(), test_invalid_json_ignored_by_default(), test_invalid_json_raises_in_strict_mode(), test_missing_file_is_accepted(), test_other_instance_file_is_kept(), test_permission_error_on_delete_is_silent_by_default(), test_permission_error_on_delete_raises_in_strict_mode() (+3 more)

### Community 72 - "app.py"
Cohesion: 0.17
Nodes (7): call_tool(), _cancel_and_observe(), _fetch_specs(), list_tools(), _progress_token(), _to_tool(), _wait_job()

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
Cohesion: 0.07
Nodes (21): _overview_extent(), clean_number(), crs_info(), enum_name(), extent_wgs84(), rect_to_list(), territory_info(), _write_csv() (+13 more)

### Community 79 - "pytest"
Cohesion: 0.09
Nodes (36): LandcoverConfig, resolve_output_parent(), _alias(), root(), test_aoi_window(), test_aoi_window_outside_raster(), test_config_is_immutable(), test_config_is_json_serializable() (+28 more)

### Community 80 - "find_source_file"
Cohesion: 0.12
Nodes (10): find_source_file(), referentials_directory(), Source, sources_for(), list_reference_sources(), _open(), test_fichier_cirad_sous_son_nom_d_origine(), test_find_source_file() (+2 more)

### Community 81 - "Règles d'architecture"
Cohesion: 0.33
Nodes (4): Bridge protocol v1 (JSON-lines + token), ~/.cynogis/connection.json discovery file, Cynogis (CLAUDE.md working rules), ~/.cynogis/tools_cache.json catalogue cache

### Community 82 - "test_referentials.py"
Cohesion: 0.11
Nodes (20): check_rules(), _covers(), is_agricultural(), map_cirad(), map_feature(), map_ocsge(), _segments(), test_cirad_974_2020_ombre_et_code_inconnu() (+12 more)

### Community 83 - "Adding a tool (@tool decorator, Param, docstring)"
Cohesion: 0.40
Nodes (4): Adding a tool (@tool decorator, Param, docstring), Edit buffer + core/edits.py JOURNAL, core/jobs.py::note warnings from shared helpers, Territory CRS: Reunion EPSG:2975, Mayotte EPSG:4471

### Community 84 - "_prepare"
Cohesion: 0.17
Nodes (10): case(), islands(), _islands_mask(), _prepare(), sample(), _texture(), _chain(), _manifest() (+2 more)

### Community 85 - "math"
Cohesion: 0.09
Nodes (27): correlate(), correlation_pairs(), correlation_pvalue(), describe_categorical(), describe_full(), describe_groups(), interpret_shape(), kurtosis() (+19 more)

### Community 86 - "_sources"
Cohesion: 0.22
Nodes (6): service_label(), _bbox_wgs84(), _cached_source(), Source, _sources(), _wfs_features()

### Community 89 - "make_confirmer"
Cohesion: 0.33
Nodes (3): build_details(), make_confirmer(), confirm()

### Community 99 - "tools/project_audit.py"
Cohesion: 0.09
Nodes (16): build_sections(), severity_counts(), verdict(), file_format(), layer_kind(), source_path(), render_map(), audit_project() (+8 more)

### Community 101 - "Phase 1 : Fiabilite des calculs de surface"
Cohesion: 0.29
Nodes (7): 1.1 Tests de surfaces de reference (2975 / 4471), 1.2 Interdire les surfaces en EPSG:4326, 1.4 Surface projetee / surface 3D (MNT), 1.5 Gestion des doubles comptes, 1.6 Validation des geometries en entree, Phase 1 : Fiabilite des calculs de surface, Phase 6 : Donnees de reference locales (MNT, DEAL/PEIGEO, Borbonica)

### Community 102 - "elevation_sample"
Cohesion: 0.20
Nodes (6): elevation_sample(), _pixel_labels(), _read_window(), _sector_index(), _slope_aspect(), _surface_factors()

### Community 103 - "Security rules (no bypass, no overwrite, no sensitive species/cadastral data)"
Cohesion: 0.33
Nodes (4): Job response and polling (get_job_status / cancel_job), Permission levels READ / CREATE / MODIFY / DESTROY, run_to_project / save_to_project output pipeline, 3.4 Audit des garde-fous

### Community 104 - "Phase 3 : Tracabilite et confidentialite"
Cohesion: 0.50
Nodes (4): 1.3 Methode plane ou ellipsoidale documentee, 3.1 Encart de tracabilite automatique, 3.2/3.3 Donnees sensibles et filtrage RGPD, Phase 3 : Tracabilite et confidentialite

### Community 105 - "BridgeError"
Cohesion: 0.19
Nodes (5): main(), BridgeError, QgisBridgeClient, test_client_reponse_illisible(), scenario()

### Community 107 - "regulatory_prescan"
Cohesion: 0.20
Nodes (6): assess(), for_territory(), zoning_state(), regulatory_prescan(), test_par_territoire(), test_pre_diagnostic()

### Community 108 - "styling.py"
Cohesion: 0.06
Nodes (33): ToolResult, clean_name(), unique_path(), to_float(), export_atlas_pdf(), get_layer(), export_map_image(), export_table() (+25 more)

### Community 109 - "Recorder"
Cohesion: 0.14
Nodes (6): Recorder, test_double_annulation_tardive_apres_99(), test_double_slic_annule_puis_echoue(), test_double_slic_demande_l_annulation(), test_real_annulation_a_99_supprime_le_temporaire(), test_real_controle_sequence_exacte()

### Community 110 - "_Sampler"
Cohesion: 0.21
Nodes (4): _cut(), _Sampler, _segment(), _systematic()

### Community 113 - "test_stats.py"
Cohesion: 0.40
Nodes (3): test_describe_basic(), test_describe_empty_and_single(), test_to_float()

### Community 114 - "_status"
Cohesion: 0.26
Nodes (11): _detached(), _outcome(), finisher(), _status(), test_i1_diagnostic_avec_statut_inattendu(), test_i1_echec_jamais_declasse_ni_code_inconnu_rejete(), test_i1_erreur_technique_apres_detachement(), test_i1_interrogations_repetees_stables() (+3 more)

### Community 115 - "_segmentation_manager"
Cohesion: 0.15
Nodes (15): _segment_step(), _segmentation_manager(), generator(), test_i1_reponse_finale_inconnue(), test_segment_annulation_attend_le_callback_et_reste_idempotente(), test_segment_annulation_depuis_qgis_sans_demande(), test_segment_annulation_tardive_conserve_la_sortie(), test_segment_detachee_erreur_technique_reste_un_echec() (+7 more)

### Community 117 - "core/terrain.py"
Cohesion: 0.22
Nodes (5): distribution(), slope_class(), SlopeClass, test_distribution(), test_slope_class_negative()

### Community 119 - "prepare_expression"
Cohesion: 0.17
Nodes (7): is_sensitive_field(), mask_sensitive(), sensitive_fields(), expression_context(), prepare_expression(), test_mask_sensitive_hides_only_sensitive_values(), test_sensitive_fields_in_filter_columns()

### Community 120 - "Zoning"
Cohesion: 0.15
Nodes (10): cache_matches(), cache_meta(), cache_paths(), cache_root(), _inpn(), read_cache_meta(), Zoning, _write_cache() (+2 more)

### Community 121 - "test_terrain.py"
Cohesion: 0.24
Nodes (7): aspect_sector(), degrees_to_percent(), test_aspect_sector(), test_aspect_sector_plat(), test_conversion_pente_aller_retour(), test_pente_45_degres_vaut_cent_pourcent(), test_slope_class()

### Community 122 - "run_to_project"
Cohesion: 0.06
Nodes (26): unique_field_name(), describe_algorithm(), get_vector_layer(), kernel_density_points(), check_geometries(), get_field_values(), select_features(), buffer() (+18 more)

### Community 123 - "_rewrite"
Cohesion: 0.18
Nodes (18): _analysis_outside_validity(), _implicit_mask(), _other_crs(), _read_bands(), _rewrite(), _rgb_mask_differs(), _rgb_without_photometric(), _set_pixel() (+10 more)

### Community 124 - "numpy"
Cohesion: 0.22
Nodes (4): _isopleth_geometries(), _isopleths(), _style(), _clean()

### Community 126 - "risky_names"
Cohesion: 0.24
Nodes (6): blocking_calls(), risky_names(), _details(), test_appels_bloquants(), test_code_anodin_ou_invalide(), test_repere_modules_et_appels_sensibles()

### Community 127 - "list_style_options"
Cohesion: 0.29
Nodes (4): describe_palettes(), describe_options(), list_style_options(), test_describe_options_contenu()

### Community 128 - "_summary"
Cohesion: 0.29
Nodes (4): list_layers(), _summary(), _tree(), _visible()

### Community 130 - "Provenance"
Cohesion: 0.16
Nodes (10): age_days(), describe_sources(), freshness(), prescan_sections(), Provenance, provenance_from_data(), test_age_never_negative_and_tolerates_garbage(), test_describe_multiple_sources_and_missing() (+2 more)

### Community 131 - "contrast_ratio"
Cohesion: 0.22
Nodes (5): contrast_ratio(), readable_text_color(), relative_luminance(), test_contraste_extremes(), test_readable_text_color()

### Community 132 - "get_palette"
Cohesion: 0.22
Nodes (6): all_palettes(), get_palette(), load_user_palettes(), test_get_palette_etiree(), test_get_palette_inconnue(), test_load_user_palettes_ignore_les_erreurs()

### Community 133 - "test_landcover_delineation.py"
Cohesion: 0.33
Nodes (4): test_annulation_specifique(), test_config_bornes_acceptees(), test_config_refusee(), test_etapes_chemins_absolus()

### Community 138 - "test_landcover_persist.py"
Cohesion: 0.07
Nodes (41): _altered_reread(), _edit_manifest(), _failing_replace(), _failing_write(), _keep(), _kernel(), _manifest(), _read_segments() (+33 more)

### Community 140 - "percent_to_degrees"
Cohesion: 0.40
Nodes (4): percent_to_degrees(), reclass_table(), test_reclass_table_degres(), test_reclass_table_pourcentage()

### Community 141 - "RecordingJobs"
Cohesion: 0.33
Nodes (3): RecordingJobs, test_plugin_project_signals_cancel_without_detaching(), test_plugin_unload_detaches_finishers_before_cancelling()

### Community 142 - "altitude_band"
Cohesion: 0.40
Nodes (3): altitude_band(), parse_bands(), test_tranches_altitude()

## Knowledge Gaps
- **40 isolated node(s):** `cynogis-server`, `metadata.txt (Cynogis Reunion-Mayotte 0.1.0)`, `1.2 Interdire les surfaces en EPSG:4326`, `1.5 Gestion des doubles comptes`, `1.6 Validation des geometries en entree` (+35 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1056 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **34 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ToolError` connect `ToolError` to `tools/webservices.py`, `common.py`, `test_segment_landcover_tool.py`, `require_field`, `test_landcover_segmentation_task.py`, `feature_request`, `JobManager`, `test_plugin_unload_detaches_real_job_manager`, `test_jobs.py`, `Dispatcher`, `test_dispatcher.py`, `AlgCall`, `tasks.py`, `ProcessingExecutor`, `test_landcover_task_finished.py`, `calculate_field`, `Schéma des paramètres`, `test_detached_landcover_task.py`, `test_prepare_landcover_tool.py`, `test_landcover_guard.py`, `select_ids`, `ToolRegistry`, `run_cleanup_steps`, `editing.py`, `jobs.py`, `PreparationConfig`, `json`, `tools/project_audit.py`, `find_source_file`, `_sources`, `tools/project_audit.py`, `elevation_sample`, `styling.py`, `_status`, `_segmentation_manager`, `BridgeServer`, `prepare_expression`, `run_to_project`?**
  _High betweenness centrality (0.096) - this node is a cross-community bridge._
- **Are the 116 inferred relationships involving `ToolError` (e.g. with `Response` and `BridgeServer`) actually correct?**
  _`ToolError` has 116 INFERRED edges - model-reasoned connections that need verification._
- **What connects `cynogis-server`, `metadata.txt (Cynogis Reunion-Mayotte 0.1.0)`, `1.2 Interdire les surfaces en EPSG:4326` to the rest of the system?**
  _40 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `BridgeError` be split into smaller, more focused modules?**
  _Cohesion score 0.14153846153846153 - nodes in this community are weakly interconnected._
- **Why does `ErrorCode` connect `ToolError` to `tools/webservices.py`, `common.py`, `test_segment_landcover_tool.py`, `require_field`, `test_landcover_segmentation_task.py`, `feature_request`, `JobManager`, `test_plugin_unload_detaches_real_job_manager`, `test_jobs.py`, `Dispatcher`, `test_dispatcher.py`, `AlgCall`, `tasks.py`, `ProcessingExecutor`, `test_landcover_task_finished.py`, `calculate_field`, `Schéma des paramètres`, `test_detached_landcover_task.py`, `test_prepare_landcover_tool.py`, `test_landcover_guard.py`, `select_ids`, `ToolRegistry`, `run_cleanup_steps`, `editing.py`, `jobs.py`, `PreparationConfig`, `json`, `tools/project_audit.py`, `find_source_file`, `tools/project_audit.py`, `elevation_sample`, `styling.py`, `_status`, `_segmentation_manager`, `BridgeServer`, `prepare_expression`, `run_to_project`?**
  _High betweenness centrality (0.082) - this node is a cross-community bridge._
- **Are the 176 inferred relationships involving `ErrorCode` (e.g. with `decode_request()` and `_protocol_error()`) actually correct?**
  _`ErrorCode` has 176 INFERRED edges - model-reasoned connections that need verification._
- **Should `tools/webservices.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05132317562149158 - nodes in this community are weakly interconnected._