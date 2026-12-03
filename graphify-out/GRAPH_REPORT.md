# Graph Report - cynogis  (2026-11-27)

## Corpus Check
- 177 files · ~149,748 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 3)

## Summary
- 3263 nodes · 9644 edges · 140 communities (114 shown, 26 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 997 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e5419640`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- BridgeError
- tools/webservices.py
- report.py
- common.py
- test_segment_landcover_tool.py
- test_landcover_prepare.py
- shapefiles.py
- Métriques paysagères
- Documentation projet
- test_landcover_task_finished.py
- test_persist_features.py
- test_landcover_segmentation_task.py
- prepare.py
- shapefile.py
- Coefficients de surface
- colors.py
- CynogisPlugin
- core/referentials.py
- check_surfaces.py
- feature_request
- JobManager
- test_jobs.py
- save_palette
- json
- test_project_audit.py
- Journal d'édition
- test_dispatcher.py
- FakeExecutor
- compute_breaks
- test_bridge_lifecycle.py
- json
- test_object_features.py
- dev_setup.py
- core/fielddata.py
- Résolution des recouvrements
- allocate
- ProcessingExecutor
- Catalogue d'algorithmes
- FakeSocket
- Distances
- persist.py
- Historique des styles
- delineate.py
- HABREF
- Tests de style
- core/stakes.py
- core/zoning.py
- Schéma des paramètres
- logging
- core/taxref.py
- test_fields.py
- Tests zonage
- test_prepare_landcover_tool.py
- PreparationControl
- Feuille de route
- test_landcover_guard.py
- ErrorCode
- test_landcover_segment.py
- ToolRegistry
- ToolError
- run_cleanup_steps
- test_landcover_delineate.py
- test_landcover_merge.py
- test_jobs.py
- qgis_pyqt_qtcore
- _finish_detached_job
- SegmentLandcover
- run_qgis_integration.py
- landcover_step_tasks.py
- test_detached_landcover_task.py
- collections_abc
- test_connection.py
- app.py
- CatalogClient
- Guide d'installation
- Règles métier réglementaires
- test_landscape.py
- common.py
- pytest
- find_source_file
- Règles d'architecture
- test_referentials.py
- Adding a tool (@tool decorator, Param, docstring)
- Recorder
- math
- _sources
- compute_coefficients
- Commandes de dev
- AlgCall
- Métadonnées plugin
- Liste blanche algorithmes
- Débogage
- Fin de tâche graphify
- Venv vs Python QGIS
- Compatibilité Qt
- Fichiers locaux
- cynogis-server
- render_map
- Phase 1 : Fiabilite des calculs de surface
- test_terrain.py
- Security rules (no bypass, no overwrite, no sensitive species/cadastral data)
- Phase 3 : Tracabilite et confidentialite
- BridgeError
- install.ps1
- Zoning
- styling.py
- build_plugin.py
- _Sampler
- TaskExecutor
- Iface
- prepare_expression
- _status
- _segmentation_manager
- BridgeServer
- pathlib
- LandscapeClass
- profile_table
- Zoning
- format_number
- run_to_project
- _rewrite
- segment.py
- style.py
- pyqgis.py
- list_style_options
- FakeClient
- FakeBridgeServer
- Provenance
- import_field_data
- test_double_nettoyage_impossible_apres_annulation
- _validate_number
- Executor
- check_rules
- _alias
- test_real_module_import_does_not_load_slic
- test_landcover_persist.py
- RecordingJobs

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
- `test_history_pop_vide()` --uses--> `StyleHistory`  [INFERRED]
  tests/unit/test_style.py → plugin/cynogis/core/stylehistory.py
- `test_diagnostics_une_seule_graine()` --uses--> `SlicConfig`  [INFERRED]
  tests/integration/test_landcover_persist.py → plugin/cynogis/landcover_processing/segment.py
- `test_diagnostics_valeurs_connues()` --uses--> `SlicConfig`  [INFERRED]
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

## Communities (140 total, 26 thin omitted)

### Community 0 - "BridgeError"
Cohesion: 0.20
Nodes (14): BridgeResult, app(), install_client(), ScriptedClient, test_bridge_failure_does_not_confirm_stop(), test_cancel_waits_for_final_confirmation(), test_cleanup_error_is_not_reported_as_clean_cancellation(), test_job_completed_before_cancellation_took_effect() (+6 more)

### Community 1 - "tools/webservices.py"
Cohesion: 0.06
Nodes (47): is_natura2000_layer(), mentions_natura2000(), capabilities_url(), catalog(), check_url(), _child_text(), _children_text(), choose_crs() (+39 more)

### Community 2 - "report.py"
Cohesion: 0.11
Nodes (20): build_html(), build_markdown(), _escape_cell(), _image_src(), normalize_sections(), normalize_table(), table_to_rows(), sections() (+12 more)

### Community 3 - "common.py"
Cohesion: 0.11
Nodes (13): Level, tool(), decorator(), Param, detect_territory(), Territory, Cynogis Plugin Icon (icon.svg), Green Map Location Pin (+5 more)

### Community 4 - "test_segment_landcover_tool.py"
Cohesion: 0.13
Nodes (33): _run(), _segmentation(), test_prevalidation_sans_tache(), test_real_chaine_complete_jusqu_a_la_couche(), test_task_annulation_des_caracteristiques(), abort_test_process(), controlled_engine(), environment() (+25 more)

### Community 5 - "test_landcover_prepare.py"
Cohesion: 0.12
Nodes (28): _crs(), _DerivedControl, _read(), _rectangle(), _run(), sample(), test_already_cancelled_preparation_creates_no_output(), test_cancellation_cleans_own_outputs() (+20 more)

### Community 6 - "shapefiles.py"
Cohesion: 0.09
Nodes (17): unique_path(), looks_like_mojibake(), export_atlas_pdf(), _from_template(), crs_from_text(), add_to_group(), add_to_project(), output_dir() (+9 more)

### Community 7 - "Métriques paysagères"
Cohesion: 0.06
Nodes (34): circularity(), division_index(), dominance(), edge_density(), effective_mesh_size(), elongation(), fractal_dimension(), interpret_metrics() (+26 more)

### Community 8 - "Documentation projet"
Cohesion: 0.05
Nodes (49): Alignement de version (0.1.0, build_plugin --bump, test_version), Architecture deux processus (serveur MCP + plugin QGIS via pont TCP), Catalogue des outils (105 + 4 internes), Catalogue d'outils relayé et cache tools_cache.json, Compatibilité QGIS 3.38+ (Qt5) et 4.x (Qt6) via compat.py, Confidentialité : masquage des champs sensibles (privacy.py), Confirmation humaine DESTROY (register_detail_provider), ~/.cynogis/connection.json (découverte du pont) (+41 more)

### Community 9 - "test_landcover_task_finished.py"
Cohesion: 0.13
Nodes (16): isolated_guard(), make_task(), _obia_job(), tool(), patched(), Recorder, spin(), step() (+8 more)

### Community 10 - "test_persist_features.py"
Cohesion: 0.08
Nodes (27): case(), test_caracteristiques_controle_de_type_incorrect(), _full_aoi(), islands(), _islands_mask(), _prepare(), sample(), _texture() (+19 more)

### Community 11 - "test_landcover_segmentation_task.py"
Cohesion: 0.10
Nodes (40): _abort(), _aoi_wkb(), _blocking(), controlled_until_cancelled(), expect_busy(), guard_free(), isolated(), make_dispatcher() (+32 more)

### Community 12 - "prepare.py"
Cohesion: 0.11
Nodes (18): aoi_window(), PreparationConfig, validate_rgb_bands(), _aoi_geometry(), _aoi_mask(), _check(), _dataset(), _json_number() (+10 more)

### Community 13 - "shapefile.py"
Cohesion: 0.11
Nodes (16): truncate_field_names(), companion_paths(), export_plan(), sidecar_messages(), sidecar_report(), SidecarReport, size_messages(), test_truncate_field_names_sans_doublon() (+8 more)

### Community 14 - "Coefficients de surface"
Cohesion: 0.08
Nodes (27): CoefficientSpec, compute_all(), coverage_ratio(), density(), floor_area_ratio(), footprint_ratio(), interpret(), _key() (+19 more)

### Community 15 - "colors.py"
Cohesion: 0.08
Nodes (20): contrast_ratio(), darken(), distinct_colors(), interpolate_ramp(), lighten(), mix(), relative_luminance(), to_hex() (+12 more)

### Community 16 - "CynogisPlugin"
Cohesion: 0.13
Nodes (4): classFactory(), CynogisPlugin, spin(), test_real_socket_cycle_on_ephemeral_port()

### Community 17 - "core/referentials.py"
Cohesion: 0.15
Nodes (8): _covers(), is_agricultural(), map_cirad(), Rule, _segments(), test_is_agricultural(), test_map_cirad_canne_selon_territoire(), test_map_cirad_repli_mots_cles()

### Community 18 - "check_surfaces.py"
Cohesion: 0.21
Nodes (5): check_site(), check_surface_3d(), square(), synthetic_dem(), utm_scale()

### Community 19 - "feature_request"
Cohesion: 0.04
Nodes (55): unique_field_name(), Pacer, get_class(), convert_area(), convert_length(), area_m2(), distance_area(), feature_request() (+47 more)

### Community 20 - "JobManager"
Cohesion: 0.17
Nodes (5): Job, JobManager, test_jobmanager_double_finalization_error_fails_job(), test_start_refuse_sur_un_gestionnaire_detache(), generator()

### Community 21 - "test_jobs.py"
Cohesion: 0.15
Nodes (25): PreparationCancelledError, _audited(), make_obia(), _req(), test_annulation_obia_detachee_attend_le_callback_reel(), test_audit_retained_output_for_direct_tool_error(), refuse_structure(), test_audit_retained_output_requires_structured_text() (+17 more)

### Community 22 - "save_palette"
Cohesion: 0.17
Nodes (7): all_palettes(), load_user_palettes(), register_palette(), validate_palette(), save_palette(), test_load_user_palettes_ignore_les_erreurs(), test_validate_palette_trop_courte()

### Community 23 - "json"
Cohesion: 0.12
Nodes (12): new_token(), remove_connection_file(), write_connection_file(), decode_request(), _protocol_error(), Request, remove_and_release_connection(), _line() (+4 more)

### Community 24 - "test_project_audit.py"
Cohesion: 0.15
Nodes (23): audit(), build_sections(), duplicate_name_findings(), _finding(), layer_findings(), add(), project_findings(), severity_counts() (+15 more)

### Community 25 - "Journal d'édition"
Cohesion: 0.10
Nodes (11): check_batch_size(), EditEntry, EditJournal, journal(), test_check_batch_size(), test_clear_cible(), test_count_for_operations(), test_describe_summary_lisible() (+3 more)

### Community 26 - "test_dispatcher.py"
Cohesion: 0.24
Nodes (13): crash(), double(), make(), metier(), _req(), supprimer(), test_decorator_checks(), test_destroy_with_confirmation() (+5 more)

### Community 27 - "FakeExecutor"
Cohesion: 0.08
Nodes (15): note(), FakeExecutor, job_invalide(), mesure_invalide(), _spy_manager(), generator(), test_apres_detachement_le_finisseur_n_est_plus_appele(), test_cancel_all_continues_after_one_job_fails() (+7 more)

### Community 28 - "compute_breaks"
Cohesion: 0.13
Nodes (20): clean_values(), compute_breaks(), _dedupe(), equal_interval(), natural_breaks(), pretty_breaks(), quantile_breaks(), standard_deviation_breaks() (+12 more)

### Community 29 - "test_bridge_lifecycle.py"
Cohesion: 0.20
Nodes (20): critical(), fake_remove(), fake_write(), patched(), plugin_env(), pushes(), raises(), test_bridge_stopped_instance_cannot_restart() (+12 more)

### Community 30 - "json"
Cohesion: 0.27
Nodes (5): AuditLog, _truncate(), test_destroy_params_never_truncated(), test_long_params_truncated(), test_writes_jsonl_and_filters()

### Community 31 - "test_object_features.py"
Cohesion: 0.10
Nodes (35): _adjacency(), extract_object_features(), ObjectFeatures, _pixel_area(), assert_invariants(), assert_matches_oracle(), _FloatSubclass, _IntSubclass (+27 more)

### Community 32 - "dev_setup.py"
Cohesion: 0.19
Nodes (11): check_python(), ensure_venv(), has_native_stubs(), install_stubs(), _is_link(), link_plugin(), load_env(), main() (+3 more)

### Community 33 - "core/fielddata.py"
Cohesion: 0.13
Nodes (12): column_key(), parse_count(), parse_date(), parse_number(), read_csv(), standardize(), suggest_columns(), test_colonnes_kobo() (+4 more)

### Community 34 - "Résolution des recouvrements"
Cohesion: 0.10
Nodes (17): _comparable(), half_plane_corners(), needs_priority_field(), rank_records(), summarize_resolution(), _as_multipolygon(), _closer_parts(), records() (+9 more)

### Community 35 - "allocate"
Cohesion: 0.25
Nodes (6): allocate(), unit_id(), test_allocation_egale_et_strate_vide(), test_allocation_impossible(), test_allocation_proportionnelle(), test_unit_id()

### Community 36 - "ProcessingExecutor"
Cohesion: 0.10
Nodes (9): Fetch, LandcoverPreparationTask, _FetchTask, _Handle, _input_layers(), _needs_main_thread(), ProcessingExecutor, forget() (+1 more)

### Community 37 - "Catalogue d'algorithmes"
Cohesion: 0.11
Nodes (13): AlgorithmSpec, get_spec(), is_allowed(), _matches(), search_algorithms(), apply_mapping(), normalize(), list_algorithms() (+5 more)

### Community 38 - "FakeSocket"
Cohesion: 0.14
Nodes (9): FakeDispatcher, FakeListener, FakeSocket, make_bridge(), request_line(), test_bridge_no_dispatch_after_stop_request(), test_bridge_socket_failure_does_not_block_others_and_is_retained(), test_bridge_stop_during_handle_line_drops_response_and_next_lines() (+1 more)

### Community 39 - "Distances"
Cohesion: 0.14
Nodes (12): distance_matrix(), nearest(), _order_key(), ordered_ring(), setback_status(), test_distance_matrix_cases_absentes(), test_nearest_egalite_reproductible(), test_nearest_k_et_distance_max() (+4 more)

### Community 40 - "persist.py"
Cohesion: 0.14
Nodes (16): _write_units(), _check(), _dataset(), _diagnostics(), _grid(), _load_inputs(), persist_segmentation(), _read_json() (+8 more)

### Community 41 - "Historique des styles"
Cohesion: 0.18
Nodes (6): StyleHistory, StyleSnapshot, test_history_derniere_couche(), test_history_ignore_xml_vide(), test_history_profondeur_limitee(), test_history_push_pop()

### Community 42 - "delineate.py"
Cohesion: 0.18
Nodes (12): DelineationControl, _load_features(), persist_delineation(), _snapshot(), _check_tables(), _directory(), persist_object_features(), _save_table() (+4 more)

### Community 43 - "HABREF"
Cohesion: 0.17
Nodes (10): correspond(), Habitat, _index(), load_correspondences(), load_typology(), match_habitats(), test_correspondances(), test_load_typology_filtre_la_typologie() (+2 more)

### Community 44 - "Tests de style"
Cohesion: 0.11
Nodes (22): get_palette(), resolve_colors(), build_categories(), normalize_geometry(), validate_symbol(), test_build_categories_couleurs_automatiques(), test_build_categories_couleurs_imposees(), test_build_categories_lignes_colorees() (+14 more)

### Community 45 - "core/stakes.py"
Cohesion: 0.09
Nodes (21): build_table(), compare_variants(), direct_label(), ring_labels(), stake_weight(), Criterion, level_for(), level_number() (+13 more)

### Community 46 - "core/zoning.py"
Cohesion: 0.16
Nodes (8): assess(), bbox_covers(), should_replace_cache(), status(), zoning_state(), test_bbox_rules(), test_pre_diagnostic(), test_statut()

### Community 47 - "Schéma des paramètres"
Cohesion: 0.09
Nodes (17): Box, layout_boxes(), page_size(), _check(), object_schema(), _type_ok(), validate_params(), _build() (+9 more)

### Community 48 - "logging"
Cohesion: 0.20
Nodes (5): QgsLogHandler, setup_logging(), teardown_logging(), run(), main()

### Community 49 - "core/taxref.py"
Cohesion: 0.10
Nodes (16): _columns(), find_file(), match_taxa(), name_key(), open_table(), read_statuses(), Statuses, Taxon (+8 more)

### Community 50 - "test_fields.py"
Cohesion: 0.08
Nodes (23): coerce_record(), coerce_value(), FieldType, _parse_date(), resolve_type(), sanitize_field_name(), clean_name(), to_ascii() (+15 more)

### Community 51 - "Tests zonage"
Cohesion: 0.16
Nodes (6): getfeature_url(), test_freshness(), test_getfeature_url_first_page_has_no_startindex(), test_getfeature_url_pagination_and_cql(), test_read_cache_meta_rejects_bad_files(), test_url_getfeature()

### Community 52 - "test_prepare_landcover_tool.py"
Cohesion: 0.12
Nodes (32): abort_test_process(), Env, environment(), final_response(), done(), make_geotiff(), params(), patched() (+24 more)

### Community 53 - "PreparationControl"
Cohesion: 0.11
Nodes (18): PreparationControl, SegmentationCancelledError, SegmentationControl, test_callback_failure_is_not_hidden(), test_cancellation_before_callback(), test_cancellation_check_failure_is_not_hidden(), test_cancellation_requested_during_callback(), progress() (+10 more)

### Community 54 - "Feuille de route"
Cohesion: 0.13
Nodes (13): Feuille de route Cynogis, Jalons, Phase 0 : Outillage du developpement, Phase 4 : Specificites de Mayotte (Chido, Fani Maore, cadastre), Phase 5 : Modules metier (EEE, ERC, FRAGSTATS, habitats), Phase 0 : Outillage du développement (prérequis), Phase 1 : Fiabilité des calculs de surface (priorité critique), Phase 2 : Robustesse réglementaire (pré-diagnostic) (+5 more)

### Community 55 - "test_landcover_guard.py"
Cohesion: 0.16
Nodes (16): expect_busy(), in_thread(), is_free(), isolated_property(), patched(), RefusingTaskManager, step(), test_executor_addtask_refusal_releases_guard() (+8 more)

### Community 56 - "ErrorCode"
Cohesion: 0.08
Nodes (41): ToolResult, describe_summary(), begin_edit(), field_type_name(), geometry_from_wkt(), get_vector_layer(), is_shapefile(), layer_field_types() (+33 more)

### Community 57 - "test_landcover_segment.py"
Cohesion: 0.12
Nodes (33): segment_rgb(), SlicConfig, assert_contract(), forbidden_slic(), irregular_mask_with_hole(), raises(), random_rgb(), rng() (+25 more)

### Community 58 - "ToolRegistry"
Cohesion: 0.10
Nodes (9): PermissionPolicy, spec_of(), ToolRegistry, ToolSpec, build_details(), make_confirmer(), confirm(), Env (+1 more)

### Community 59 - "ToolError"
Cohesion: 0.06
Nodes (23): ToolError, export_map_image(), export_table(), _output_path(), _project_target(), save_project(), _save_project_details(), _write_csv() (+15 more)

### Community 60 - "run_cleanup_steps"
Cohesion: 0.12
Nodes (6): run_cleanup_steps(), test_cleanup_accepts_empty_sequence(), test_cleanup_collects_multiple_errors(), test_cleanup_continues_after_failure(), test_cleanup_does_not_swallow_process_interruptions(), test_cleanup_executes_every_step_in_order()

### Community 61 - "test_landcover_delineate.py"
Cohesion: 0.14
Nodes (17): DelineationConfig, _band(), _delineate(), Recorder, test_double_echec_de_vectorisation_nettoie(), test_double_unite_morcelee_refusee(), test_real_annulation_a_chaque_checkpoint(), test_real_caracteristiques_annulation() (+9 more)

### Community 62 - "test_landcover_merge.py"
Cohesion: 0.14
Nodes (12): merge_segments(), MergeResult, _merge(), _tables(), test_arete_inconnue_refusee(), test_egalite_de_couleur_frontiere_la_plus_longue(), test_ilot_isole_conserve(), test_independance_de_l_ordre() (+4 more)

### Community 63 - "test_jobs.py"
Cohesion: 0.11
Nodes (24): boucle(), calcul(), effacer(), erreur_avant(), lecture(), make(), sans_etape(), telechargement() (+16 more)

### Community 64 - "qgis_pyqt_qtcore"
Cohesion: 0.32
Nodes (3): acquire_landcover_guard(), release(), _application()

### Community 65 - "_finish_detached_job"
Cohesion: 0.22
Nodes (9): DetachedJobOutcome, _detail_text(), _finish_detached_job(), test_outcome_annulation_tardive_conserve_le_repertoire(), test_outcome_details_de_l_erreur_principale_prioritaires(), test_outcome_n_extrait_jamais_un_chemin_du_message(), test_outcome_rejette_les_chemins_non_textuels(), test_outcome_repli_sur_le_resultat() (+1 more)

### Community 67 - "run_qgis_integration.py"
Cohesion: 0.24
Nodes (8): bootstrap(), build_bundle(), command(), _fail(), find_launcher(), isolated_env(), main(), probe()

### Community 68 - "landcover_step_tasks.py"
Cohesion: 0.10
Nodes (10): _absolute_paths(), DelineateLandcover, ExtractLandcoverFeatures, DelineationCancelledError, FeatureExtractionCancelledError, FeatureExtractionControl, LandcoverStepTask, _run_delineation() (+2 more)

### Community 69 - "test_detached_landcover_task.py"
Cohesion: 0.18
Nodes (21): PrepareLandcover, _crs_wkt(), expect_busy_start(), guard_free(), isolated(), make_obia_dispatcher(), obia(), make_sample() (+13 more)

### Community 70 - "collections_abc"
Cohesion: 0.14
Nodes (3): ndvi_deviation(), ndvi_range(), test_ndvi_controle()

### Community 71 - "test_connection.py"
Cohesion: 0.18
Nodes (11): conn_file(), _deny_unlink(), test_invalid_json_ignored_by_default(), test_invalid_json_raises_in_strict_mode(), test_missing_file_is_accepted(), test_other_instance_file_is_kept(), test_permission_error_on_delete_is_silent_by_default(), test_permission_error_on_delete_raises_in_strict_mode() (+3 more)

### Community 72 - "app.py"
Cohesion: 0.17
Nodes (7): call_tool(), _cancel_and_observe(), _fetch_specs(), list_tools(), _progress_token(), _to_tool(), _wait_job()

### Community 74 - "Guide d'installation"
Cohesion: 0.22
Nodes (10): scripts/build_plugin.py --bump --repo, Variable CYNOGIS_REFERENTIALS_DIR, cynogis-server.exe, Guide d'installation Cynogis (poste entreprise), Branchement du client MCP (Claude Code, Claude Desktop, Codex), Partage réseau \\SERVEUR\Cynogis (plugins, serveur, referentials), Dépôt QGIS privé (plugins.xml), Tableau de dépannage (QGIS_UNAVAILABLE, BUSY, UNKNOWN…) (+2 more)

### Community 76 - "Règles métier réglementaires"
Cohesion: 0.22
Nodes (5): 2.1 Fichier de configuration des seuils, 2.3 Exclure Natura 2000, 2.4/2.5 Zonages Reunion et Mayotte, 2.6 Pre-diagnostic 100 % deterministe, Phase 2 : Robustesse reglementaire (pre-diagnostic)

### Community 77 - "test_landscape.py"
Cohesion: 0.12
Nodes (13): classes_for(), score_match(), suggest_mapping(), validate_codes(), list_landscape_classes(), test_classes_for_territoire_inconnu(), test_classes_specifiques_territoire(), test_merge_nomenclature_refuse() (+5 more)

### Community 78 - "common.py"
Cohesion: 0.04
Nodes (44): _overview_extent(), _reference_areas(), clean_number(), crs_info(), dissolved_areas(), enum_name(), extent_wgs84(), file_format() (+36 more)

### Community 79 - "pytest"
Cohesion: 0.09
Nodes (35): LandcoverConfig, resolve_output_parent(), _alias(), test_annulation_specifique(), test_config_refusee(), root(), test_aoi_window(), test_aoi_window_outside_raster() (+27 more)

### Community 80 - "find_source_file"
Cohesion: 0.12
Nodes (10): find_source_file(), referentials_directory(), Source, sources_for(), list_reference_sources(), _open(), test_fichier_cirad_sous_son_nom_d_origine(), test_find_source_file() (+2 more)

### Community 81 - "Règles d'architecture"
Cohesion: 0.33
Nodes (4): Bridge protocol v1 (JSON-lines + token), ~/.cynogis/connection.json discovery file, Cynogis (CLAUDE.md working rules), ~/.cynogis/tools_cache.json catalogue cache

### Community 82 - "test_referentials.py"
Cohesion: 0.22
Nodes (11): map_feature(), map_ocsge(), test_cirad_974_2020_ombre_et_code_inconnu(), test_cirad_974_2020_par_code(), test_cirad_974_millesimes_meme_nomenclature(), test_cirad_976_2023_par_code(), test_map_feature_selon_la_source(), test_map_ocsge() (+3 more)

### Community 83 - "Adding a tool (@tool decorator, Param, docstring)"
Cohesion: 0.40
Nodes (4): Adding a tool (@tool decorator, Param, docstring), Edit buffer + core/edits.py JOURNAL, core/jobs.py::note warnings from shared helpers, Territory CRS: Reunion EPSG:2975, Mayotte EPSG:4471

### Community 84 - "Recorder"
Cohesion: 0.14
Nodes (6): Recorder, test_double_annulation_tardive_apres_99(), test_double_slic_annule_puis_echoue(), test_double_slic_demande_l_annulation(), test_real_annulation_a_99_supprime_le_temporaire(), test_real_controle_sequence_exacte()

### Community 85 - "math"
Cohesion: 0.07
Nodes (32): correlate(), correlation_pairs(), correlation_pvalue(), describe(), describe_categorical(), describe_full(), describe_groups(), interpret_shape() (+24 more)

### Community 86 - "_sources"
Cohesion: 0.13
Nodes (9): service_label(), _bbox_wgs84(), _cached_source(), _is_cancel(), _local_source(), _only_fields(), Source, _sources() (+1 more)

### Community 87 - "compute_coefficients"
Cohesion: 0.22
Nodes (6): compute_coefficients(), _geometries(), landscape_metrics(), _load_zones(), _polygon_layer(), _zones_of()

### Community 89 - "AlgCall"
Cohesion: 0.18
Nodes (7): AlgCall, Pause, run_now(), test_run_now(), algo(), steps(), test_config_bornes_acceptees()

### Community 99 - "render_map"
Cohesion: 0.18
Nodes (3): render_map(), _overview_map(), _project_facts()

### Community 101 - "Phase 1 : Fiabilite des calculs de surface"
Cohesion: 0.29
Nodes (7): 1.1 Tests de surfaces de reference (2975 / 4471), 1.2 Interdire les surfaces en EPSG:4326, 1.4 Surface projetee / surface 3D (MNT), 1.5 Gestion des doubles comptes, 1.6 Validation des geometries en entree, Phase 1 : Fiabilite des calculs de surface, Phase 6 : Donnees de reference locales (MNT, DEAL/PEIGEO, Borbonica)

### Community 102 - "test_terrain.py"
Cohesion: 0.06
Nodes (26): altitude_band(), aspect_sector(), degrees_to_percent(), distribution(), parse_bands(), percent_to_degrees(), reclass_table(), slope_class() (+18 more)

### Community 103 - "Security rules (no bypass, no overwrite, no sensitive species/cadastral data)"
Cohesion: 0.33
Nodes (4): Job response and polling (get_job_status / cancel_job), Permission levels READ / CREATE / MODIFY / DESTROY, run_to_project / save_to_project output pipeline, 3.4 Audit des garde-fous

### Community 104 - "Phase 3 : Tracabilite et confidentialite"
Cohesion: 0.50
Nodes (4): 1.3 Methode plane ou ellipsoidale documentee, 3.1 Encart de tracabilite automatique, 3.2/3.3 Donnees sensibles et filtrage RGPD, Phase 3 : Tracabilite et confidentialite

### Community 105 - "BridgeError"
Cohesion: 0.19
Nodes (5): main(), BridgeError, QgisBridgeClient, test_client_reponse_illisible(), scenario()

### Community 107 - "Zoning"
Cohesion: 0.18
Nodes (8): cache_matches(), cache_meta(), for_territory(), _inpn(), Zoning, regulatory_prescan(), test_cache_meta_roundtrip_and_matching(), test_par_territoire()

### Community 108 - "styling.py"
Cohesion: 0.12
Nodes (19): _apply(), apply_categorized_style(), apply_graduated_style(), apply_landscape_style(), apply_single_style(), _categorized(), _distinct_values(), get_layer_style() (+11 more)

### Community 109 - "build_plugin.py"
Cohesion: 0.26
Nodes (6): build_zip(), bump_version(), main(), read_metadata(), write_repository(), write_version()

### Community 110 - "_Sampler"
Cohesion: 0.21
Nodes (4): _cut(), _Sampler, _segment(), _systematic()

### Community 113 - "prepare_expression"
Cohesion: 0.29
Nodes (3): expression_context(), prepare_expression(), stake_scoring()

### Community 114 - "_status"
Cohesion: 0.26
Nodes (11): _detached(), _outcome(), finisher(), _status(), test_i1_diagnostic_avec_statut_inattendu(), test_i1_echec_jamais_declasse_ni_code_inconnu_rejete(), test_i1_erreur_technique_apres_detachement(), test_i1_interrogations_repetees_stables() (+3 more)

### Community 115 - "_segmentation_manager"
Cohesion: 0.15
Nodes (15): _segment_step(), _segmentation_manager(), generator(), test_i1_reponse_finale_inconnue(), test_segment_annulation_attend_le_callback_et_reste_idempotente(), test_segment_annulation_depuis_qgis_sans_demande(), test_segment_annulation_tardive_conserve_la_sortie(), test_segment_detachee_erreur_technique_reste_un_echec() (+7 more)

### Community 116 - "BridgeServer"
Cohesion: 0.12
Nodes (6): Response, BridgeServer, Dispatcher, finish(), collecting(), render_notes()

### Community 118 - "LandscapeClass"
Cohesion: 0.25
Nodes (4): LandscapeClass, merge_nomenclature(), register(), test_merge_nomenclature_valide()

### Community 119 - "profile_table"
Cohesion: 0.07
Nodes (15): is_sensitive_field(), mask_sensitive(), sensitive_fields(), check_geometries(), _error_kind(), geometry_report(), _geometry_repr(), get_features() (+7 more)

### Community 120 - "Zoning"
Cohesion: 0.27
Nodes (5): cache_paths(), cache_root(), read_cache_meta(), _write_cache(), test_cache_root_env_override()

### Community 121 - "format_number"
Cohesion: 0.33
Nodes (4): format_number(), range_labels(), test_format_number_francais(), test_range_labels()

### Community 122 - "run_to_project"
Cohesion: 0.06
Nodes (26): ErrorCode, _allowed(), describe_algorithm(), run_algorithm(), kernel_density_points(), buffer(), create_study_area_buffers(), dissolve() (+18 more)

### Community 123 - "_rewrite"
Cohesion: 0.18
Nodes (18): _analysis_outside_validity(), _implicit_mask(), _read_bands(), _rewrite(), _rgb_mask_differs(), _rgb_without_photometric(), _set_pixel(), mutate() (+10 more)

### Community 124 - "segment.py"
Cohesion: 0.25
Nodes (3): _masked_gaussian(), _positive_float(), test_masked_gaussian_ignore_l_exterieur_et_conserve_une_couleur_uniforme()

### Community 125 - "style.py"
Cohesion: 0.12
Nodes (12): parse_color(), readable_text_color(), with_alpha(), _lookup(), _number(), validate_labels(), test_parse_color(), test_parse_color_refuse() (+4 more)

### Community 126 - "pyqgis.py"
Cohesion: 0.09
Nodes (11): blocking_calls(), risky_names(), _as_generator(), _details(), execute_pyqgis(), _failure(), _fetch(), _run_algorithm() (+3 more)

### Community 127 - "list_style_options"
Cohesion: 0.29
Nodes (4): describe_palettes(), describe_options(), list_style_options(), test_describe_options_contenu()

### Community 128 - "FakeClient"
Cohesion: 0.29
Nodes (5): FakeClient, test_wait_job_annule_dans_qgis(), scenario(), test_wait_job_delai_depasse(), test_wait_job_interroge_jusqu_au_resultat()

### Community 130 - "Provenance"
Cohesion: 0.16
Nodes (10): age_days(), describe_sources(), freshness(), prescan_sections(), Provenance, provenance_from_data(), test_age_never_negative_and_tolerates_garbage(), test_describe_multiple_sources_and_missing() (+2 more)

### Community 132 - "test_double_nettoyage_impossible_apres_annulation"
Cohesion: 0.33
Nodes (4): _failing_write(), test_double_nettoyage_impossible_apres_annulation(), test_double_rmtree_en_echec(), blocked()

### Community 138 - "test_landcover_persist.py"
Cohesion: 0.07
Nodes (42): _altered_reread(), _edit_manifest(), _failing_close(), _failing_replace(), _keep(), _kernel(), _manifest(), _other_crs() (+34 more)

## Knowledge Gaps
- **40 isolated node(s):** `cynogis-server`, `metadata.txt (Cynogis Reunion-Mayotte 0.1.0)`, `1.2 Interdire les surfaces en EPSG:4326`, `1.5 Gestion des doubles comptes`, `1.6 Validation des geometries en entree` (+35 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1053 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **26 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ToolError` connect `ToolError` to `tools/webservices.py`, `common.py`, `import_field_data`, `test_segment_landcover_tool.py`, `shapefiles.py`, `test_landcover_task_finished.py`, `test_landcover_segmentation_task.py`, `feature_request`, `JobManager`, `test_jobs.py`, `save_palette`, `json`, `test_dispatcher.py`, `FakeExecutor`, `test_bridge_lifecycle.py`, `ProcessingExecutor`, `Schéma des paramètres`, `test_prepare_landcover_tool.py`, `test_landcover_guard.py`, `ErrorCode`, `ToolRegistry`, `test_jobs.py`, `qgis_pyqt_qtcore`, `_finish_detached_job`, `test_detached_landcover_task.py`, `common.py`, `find_source_file`, `_sources`, `compute_coefficients`, `AlgCall`, `render_map`, `test_terrain.py`, `styling.py`, `prepare_expression`, `_status`, `_segmentation_manager`, `BridgeServer`, `profile_table`, `run_to_project`, `pyqgis.py`?**
  _High betweenness centrality (0.092) - this node is a cross-community bridge._
- **Are the 116 inferred relationships involving `ToolError` (e.g. with `Response` and `BridgeServer`) actually correct?**
  _`ToolError` has 116 INFERRED edges - model-reasoned connections that need verification._
- **What connects `cynogis-server`, `metadata.txt (Cynogis Reunion-Mayotte 0.1.0)`, `1.2 Interdire les surfaces en EPSG:4326` to the rest of the system?**
  _40 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `tools/webservices.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05630834086118639 - nodes in this community are weakly interconnected._
- **Why does `ErrorCode` connect `run_to_project` to `tools/webservices.py`, `common.py`, `import_field_data`, `test_segment_landcover_tool.py`, `shapefiles.py`, `test_landcover_task_finished.py`, `test_landcover_segmentation_task.py`, `feature_request`, `JobManager`, `test_jobs.py`, `save_palette`, `json`, `test_dispatcher.py`, `FakeExecutor`, `test_bridge_lifecycle.py`, `ProcessingExecutor`, `Schéma des paramètres`, `test_prepare_landcover_tool.py`, `test_landcover_guard.py`, `ErrorCode`, `ToolRegistry`, `ToolError`, `test_jobs.py`, `qgis_pyqt_qtcore`, `_finish_detached_job`, `test_detached_landcover_task.py`, `common.py`, `find_source_file`, `_sources`, `compute_coefficients`, `AlgCall`, `render_map`, `test_terrain.py`, `styling.py`, `prepare_expression`, `_status`, `_segmentation_manager`, `BridgeServer`, `profile_table`, `pyqgis.py`?**
  _High betweenness centrality (0.085) - this node is a cross-community bridge._
- **Are the 176 inferred relationships involving `ErrorCode` (e.g. with `decode_request()` and `_protocol_error()`) actually correct?**
  _`ErrorCode` has 176 INFERRED edges - model-reasoned connections that need verification._
- **Should `report.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10967741935483871 - nodes in this community are weakly interconnected._