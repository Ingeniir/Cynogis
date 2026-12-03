# Graph Report - cynogis  (2026-12-03)

## Corpus Check
- 193 files · ~166,766 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 3)

## Summary
- 3598 nodes · 10634 edges · 155 communities (123 shown, 32 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 1025 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `850b802d`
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
- numpy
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
- ProcessingExecutor
- Catalogue d'algorithmes
- test_landcover_task_finished.py
- core/landcover_quality.py
- _sibling
- Historique des styles
- persist.py
- HABREF
- Tests de style
- core/stakes.py
- select_ids
- Schéma des paramètres
- logging
- test_fields.py
- test_detached_landcover_task.py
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
- editing.py
- contrast_ratio
- _finish_detached_job
- AlgCall
- os
- landcover_step_tasks.py
- test_dispatcher.py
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
- test_job_lance_pendant_la_confirmation
- math
- _sources
- _FetchTask
- Commandes de dev
- calculate_field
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
- ToolResult
- Recorder
- BridgeServer
- simplify_landcover
- Iface
- _prepare
- _status
- _segmentation_manager
- Executor
- core/terrain.py
- render_map
- to_json_value
- Zoning
- _Sampler
- audit.py
- get_palette
- ToolError
- test_oracle_on_several_small_grids
- make_confirmer
- landcover_cleanup.py
- refresh_layer
- FakeBridgeServer
- Provenance
- TaskExecutor
- _pyqgis_abi.py
- delineate.py
- check_geometries
- test_landcover_delineation.py
- object_features.py
- json
- test_landcover_persist.py
- list_style_options
- Env
- format_number
- _closer_parts
- execute_pyqgis
- test_double_nettoyage_impossible_apres_annulation
- assess
- list_coefficients
- RecordingJobs
- circularity
- _failing_replace

## God Nodes (most connected - your core abstractions)
1. `ToolError` - 254 edges
2. `ErrorCode` - 227 edges
3. `ToolResult` - 118 edges
4. `get_vector_layer()` - 107 edges
5. `feature_request()` - 75 edges
6. `geometry_kind()` - 62 edges
7. `Level` - 60 edges
8. `require_field()` - 60 edges
9. `to_json_value()` - 57 edges
10. `distance_area()` - 57 edges

## Surprising Connections (you probably didn't know these)
- `test_response_encode_job_id()` --uses--> `Response`  [INFERRED]
  tests/unit/test_jobs.py → plugin/cynogis/bridge/protocol.py
- `test_config_bornes_acceptees()` --uses--> `DelineationConfig`  [INFERRED]
  tests/unit/test_landcover_delineation.py → plugin/cynogis/core/landcover.py
- `test_annulation_reconnue_par_les_jobs()` --uses--> `LandcoverCancelledError`  [INFERRED]
  tests/unit/test_landcover_execution.py → plugin/cynogis/core/landcover_execution.py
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

## Communities (155 total, 32 thin omitted)

### Community 0 - "BridgeError"
Cohesion: 0.17
Nodes (16): BridgeResult, app(), test_wait_job_annule_dans_qgis(), scenario(), install_client(), ScriptedClient, test_bridge_failure_does_not_confirm_stop(), test_cancel_waits_for_final_confirmation() (+8 more)

### Community 1 - "tools/webservices.py"
Cohesion: 0.05
Nodes (48): Fetch, is_natura2000_layer(), capabilities_url(), catalog(), check_url(), _child_text(), _children_text(), choose_crs() (+40 more)

### Community 2 - "report.py"
Cohesion: 0.11
Nodes (20): build_html(), build_markdown(), _escape_cell(), _image_src(), normalize_sections(), normalize_table(), table_to_rows(), sections() (+12 more)

### Community 3 - "common.py"
Cohesion: 0.09
Nodes (15): FieldType, resolve_type(), unique_field_name(), to_ascii(), Level, tool(), decorator(), Param (+7 more)

### Community 4 - "test_delineate_landcover_tool.py"
Cohesion: 0.08
Nodes (44): abort_test_process(), capturing_engine(), engine(), controlled_engine(), environment(), final_response(), done(), guard_free() (+36 more)

### Community 5 - "test_landcover_prepare.py"
Cohesion: 0.10
Nodes (35): _crs(), _DuckControl, _read(), _rectangle(), _rgbi(), _run(), sample(), test_already_cancelled_preparation_creates_no_output() (+27 more)

### Community 6 - "landcover_classify.py"
Cohesion: 0.12
Nodes (16): classify(), _code(), Condition, load_rules(), _number(), parse_rules(), Rule, Rules (+8 more)

### Community 7 - "Métriques paysagères"
Cohesion: 0.07
Nodes (33): division_index(), dominance(), edge_density(), effective_mesh_size(), elongation(), fractal_dimension(), interpret_metrics(), largest_patch_index() (+25 more)

### Community 8 - "Documentation projet"
Cohesion: 0.05
Nodes (49): Alignement de version (0.1.0, build_plugin --bump, test_version), Architecture deux processus (serveur MCP + plugin QGIS via pont TCP), Catalogue des outils (105 + 4 internes), Catalogue d'outils relayé et cache tools_cache.json, Compatibilité QGIS 3.38+ (Qt5) et 4.x (Qt6) via compat.py, Confidentialité : masquage des champs sensibles (privacy.py), Confirmation humaine DESTROY (register_detail_provider), ~/.cynogis/connection.json (découverte du pont) (+41 more)

### Community 9 - "shapefile.py"
Cohesion: 0.11
Nodes (16): truncate_field_names(), companion_paths(), export_plan(), sidecar_messages(), sidecar_report(), SidecarReport, size_messages(), test_truncate_field_names_sans_doublon() (+8 more)

### Community 10 - "test_persist_features.py"
Cohesion: 0.09
Nodes (29): _analysis_outside_validity(), _implicit_mask(), _read_bands(), _rewrite(), _rgb_mask_differs(), _rgb_without_photometric(), mutate(), _zero_aoi_and_analysis() (+21 more)

### Community 11 - "test_landcover_segmentation_task.py"
Cohesion: 0.09
Nodes (41): SegmentLandcover, _abort(), _aoi_wkb(), _blocking(), controlled_until_cancelled(), expect_busy(), guard_free(), isolated() (+33 more)

### Community 12 - "numpy"
Cohesion: 0.10
Nodes (17): aoi_window(), coarse_window(), resampling_factor(), validate_nir_band(), _validate_number(), _aoi_geometry(), _aoi_mask(), _check() (+9 more)

### Community 14 - "Coefficients de surface"
Cohesion: 0.09
Nodes (25): CoefficientSpec, compute_all(), coverage_ratio(), density(), floor_area_ratio(), footprint_ratio(), interpret(), _key() (+17 more)

### Community 15 - "colors.py"
Cohesion: 0.12
Nodes (15): darken(), interpolate_ramp(), lighten(), mix(), parse_color(), to_hex(), to_rgba_string(), test_interpolate_ramp_extremites_conservees() (+7 more)

### Community 16 - "CynogisPlugin"
Cohesion: 0.13
Nodes (4): classFactory(), CynogisPlugin, spin(), test_real_socket_cycle_on_ephemeral_port()

### Community 17 - "integration/test_landcover_simplify.py"
Cohesion: 0.08
Nodes (41): add_pays_code(), area(), by_class(), copy_real(), coverage_a(), coverage_from_wkt(), coverage_validate(), ellipsoidal() (+33 more)

### Community 18 - "get_vector_layer"
Cohesion: 0.06
Nodes (29): _allowed(), describe_algorithm(), run_algorithm(), get_vector_layer(), kernel_density_points(), buffer(), create_study_area_buffers(), dissolve() (+21 more)

### Community 19 - "feature_request"
Cohesion: 0.04
Nodes (69): build_table(), Pacer, needs_priority_field(), convert_area(), convert_length(), compute_coefficients(), _geometries(), landscape_metrics() (+61 more)

### Community 20 - "JobManager"
Cohesion: 0.15
Nodes (4): Job, JobManager, test_jobmanager_double_finalization_error_fails_job(), test_cancel_all_continues_after_one_job_fails()

### Community 21 - "test_jobs.py"
Cohesion: 0.12
Nodes (42): LandcoverCancelledError, _audited(), make(), make_obia(), _req(), test_annulation(), test_annulation_obia_detachee_attend_le_callback_reel(), test_annulation_pendant_une_pause() (+34 more)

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
Cohesion: 0.11
Nodes (10): check_batch_size(), EditEntry, EditJournal, journal(), test_check_batch_size(), test_clear_cible(), test_count_for_operations(), test_describe_summary_lisible() (+2 more)

### Community 26 - "test_fielddata.py"
Cohesion: 0.13
Nodes (12): column_key(), parse_count(), parse_date(), parse_number(), read_csv(), standardize(), suggest_columns(), test_colonnes_kobo() (+4 more)

### Community 27 - "FakeExecutor"
Cohesion: 0.15
Nodes (7): note(), FakeExecutor, job_invalide(), mesure_invalide(), test_echec_de_fermeture_detache_reste_un_echec_technique(), generator(), test_notes_ajoutees_aux_warnings()

### Community 28 - "compute_breaks"
Cohesion: 0.13
Nodes (20): clean_values(), compute_breaks(), _dedupe(), equal_interval(), natural_breaks(), pretty_breaks(), quantile_breaks(), standard_deviation_breaks() (+12 more)

### Community 29 - "test_bridge_lifecycle.py"
Cohesion: 0.14
Nodes (9): FakeDispatcher, FakeListener, FakeSocket, make_bridge(), request_line(), test_bridge_no_dispatch_after_stop_request(), test_bridge_socket_failure_does_not_block_others_and_is_retained(), test_bridge_stop_during_handle_line_drops_response_and_next_lines() (+1 more)

### Community 30 - "test_landcover_outputs_purge.py"
Cohesion: 0.11
Nodes (24): age(), deleted_names(), env(), junction(), outside(), refusals(), snapshot(), test_t1_confirmation_refusee_rien_supprime() (+16 more)

### Community 31 - "test_object_features.py"
Cohesion: 0.15
Nodes (25): extract_object_features(), ObjectFeatures, _FloatSubclass, _IntSubclass, labels_of(), raises(), test_colors_outside_mask_have_no_effect(), test_constant_rgb_has_exact_mean_and_zero_std() (+17 more)

### Community 32 - "core/landcover_simplify.py"
Cohesion: 0.09
Nodes (17): area_drift(), compare_units(), node_grid_rings(), _positive(), resolve_tolerance(), total_preserved(), test_area_drift_per_class_and_two_percent_threshold(), test_bad_pixel_size_is_refused() (+9 more)

### Community 33 - "core/taxref.py"
Cohesion: 0.11
Nodes (15): _columns(), find_file(), match_taxa(), name_key(), open_table(), read_statuses(), Statuses, Taxon (+7 more)

### Community 34 - "Résolution des recouvrements"
Cohesion: 0.16
Nodes (14): _comparable(), half_plane_corners(), rank_records(), summarize_resolution(), records(), test_egalite_stable(), test_half_plane_centres_confondus(), test_half_plane_contient_le_milieu_cote_a() (+6 more)

### Community 35 - "allocate"
Cohesion: 0.25
Nodes (6): allocate(), unit_id(), test_allocation_egale_et_strate_vide(), test_allocation_impossible(), test_allocation_proportionnelle(), test_unit_id()

### Community 36 - "ProcessingExecutor"
Cohesion: 0.23
Nodes (3): LandcoverStepTask, _Handle, ProcessingExecutor

### Community 37 - "Catalogue d'algorithmes"
Cohesion: 0.11
Nodes (14): AlgorithmSpec, get_spec(), is_allowed(), _matches(), search_algorithms(), normalize(), list_algorithms(), test_liste_blanche() (+6 more)

### Community 38 - "test_landcover_task_finished.py"
Cohesion: 0.17
Nodes (16): isolated_guard(), make_task(), _obia_job(), tool(), patched(), Recorder, spin(), step() (+8 more)

### Community 39 - "core/landcover_quality.py"
Cohesion: 0.23
Nodes (6): confusion_metrics(), group_of(), test_cas_limites(), test_group_of(), test_matrice_calculee_a_la_main(), test_reference_indeterminee_exclue_symetriquement()

### Community 41 - "Historique des styles"
Cohesion: 0.16
Nodes (6): StyleHistory, StyleSnapshot, test_history_derniere_couche(), test_history_ignore_xml_vide(), test_history_profondeur_limitee(), test_history_push_pop()

### Community 42 - "persist.py"
Cohesion: 0.11
Nodes (19): _write_units(), _check(), _dataset(), _diagnostics(), _grid(), _load_inputs(), persist_segmentation(), _read_json() (+11 more)

### Community 43 - "HABREF"
Cohesion: 0.17
Nodes (10): correspond(), Habitat, _index(), load_correspondences(), load_typology(), match_habitats(), test_correspondances(), test_load_typology_filtre_la_typologie() (+2 more)

### Community 44 - "Tests de style"
Cohesion: 0.11
Nodes (22): build_categories(), _lookup(), normalize_geometry(), _number(), validate_labels(), validate_symbol(), test_build_categories_couleurs_automatiques(), test_build_categories_couleurs_imposees() (+14 more)

### Community 45 - "core/stakes.py"
Cohesion: 0.10
Nodes (20): compare_variants(), direct_label(), ring_labels(), stake_weight(), Criterion, level_for(), level_number(), Override (+12 more)

### Community 46 - "select_ids"
Cohesion: 0.16
Nodes (12): select_ids(), _change_geometries(), _conform(), _delete_features_details(), _geometries(), _measure(), merge_features(), move_features() (+4 more)

### Community 47 - "Schéma des paramètres"
Cohesion: 0.21
Nodes (9): _check(), object_schema(), _type_ok(), validate_params(), test_defaults_applied(), test_integer_float_coerced(), test_invalid(), test_items_enum() (+1 more)

### Community 48 - "logging"
Cohesion: 0.24
Nodes (3): QgsLogHandler, setup_logging(), teardown_logging()

### Community 49 - "test_fields.py"
Cohesion: 0.13
Nodes (16): coerce_record(), coerce_value(), _parse_date(), sanitize_field_name(), test_coerce_record_champ_inconnu_strict(), test_coerce_record_non_strict(), test_coerce_value(), test_coerce_value_date_invalide() (+8 more)

### Community 50 - "test_detached_landcover_task.py"
Cohesion: 0.14
Nodes (26): PrepareLandcover, PreparationConfig, _crs_wkt(), expect_busy_start(), guard_free(), isolated(), make_obia_dispatcher(), obia() (+18 more)

### Community 51 - "Tests zonage"
Cohesion: 0.14
Nodes (8): getfeature_url(), status(), test_freshness(), test_getfeature_url_first_page_has_no_startindex(), test_getfeature_url_pagination_and_cql(), test_read_cache_meta_rejects_bad_files(), test_statut(), test_url_getfeature()

### Community 52 - "test_prepare_landcover_tool.py"
Cohesion: 0.14
Nodes (35): abort_test_process(), environment(), final_response(), done(), make_geotiff(), params(), patched(), _plain() (+27 more)

### Community 53 - "LandcoverControl"
Cohesion: 0.16
Nodes (12): LandcoverControl, test_annulation_reconnue_par_les_jobs(), test_callback_failure_is_not_hidden(), test_cancellation_before_callback(), test_cancellation_check_failure_is_not_hidden(), test_cancellation_requested_during_callback(), progress(), test_default_control_does_nothing() (+4 more)

### Community 54 - "Feuille de route"
Cohesion: 0.13
Nodes (13): Feuille de route Cynogis, Jalons, Phase 0 : Outillage du developpement, Phase 4 : Specificites de Mayotte (Chido, Fani Maore, cadastre), Phase 5 : Modules metier (EEE, ERC, FRAGSTATS, habitats), Phase 0 : Outillage du développement (prérequis), Phase 1 : Fiabilité des calculs de surface (priorité critique), Phase 2 : Robustesse réglementaire (pré-diagnostic) (+5 more)

### Community 55 - "test_landcover_guard.py"
Cohesion: 0.13
Nodes (15): expect_busy(), in_thread(), is_free(), isolated_property(), patched(), RefusingTaskManager, test_executor_addtask_refusal_releases_guard(), test_executor_constructor_failure_releases_guard() (+7 more)

### Community 56 - "test_evaluate_landcover_tool.py"
Cohesion: 0.40
Nodes (7): layers(), _run(), _square(), test_matrice_et_accord(), test_niveau_code_et_desaccord(), test_reference_avec_recouvrements_signalee(), test_reference_hors_nomenclature_refusee()

### Community 57 - "test_landcover_segment.py"
Cohesion: 0.09
Nodes (37): _masked_gaussian(), _positive_float(), segment_rgb(), SlicConfig, assert_contract(), forbidden_slic(), irregular_mask_with_hole(), raises() (+29 more)

### Community 58 - "Dispatcher"
Cohesion: 0.11
Nodes (10): AuditLog, Dispatcher, PermissionPolicy, spec_of(), ToolRegistry, ToolSpec, Env, env() (+2 more)

### Community 59 - "tasks.py"
Cohesion: 0.17
Nodes (3): _input_layers(), _needs_main_thread(), _take_layers()

### Community 60 - "run_cleanup_steps"
Cohesion: 0.13
Nodes (6): run_cleanup_steps(), test_cleanup_accepts_empty_sequence(), test_cleanup_collects_multiple_errors(), test_cleanup_continues_after_failure(), test_cleanup_does_not_swallow_process_interruptions(), test_cleanup_executes_every_step_in_order()

### Community 61 - "test_landcover_delineate.py"
Cohesion: 0.11
Nodes (23): DelineationConfig, _band(), _delineate(), _fields(), Recorder, test_double_echec_de_vectorisation_nettoie(), test_double_unite_morcelee_refusee(), test_real_annulation_a_chaque_checkpoint() (+15 more)

### Community 62 - "test_landcover_merge.py"
Cohesion: 0.27
Nodes (10): _merge(), _tables(), test_arete_inconnue_refusee(), test_egalite_de_couleur_frontiere_la_plus_longue(), test_ilot_isole_conserve(), test_independance_de_l_ordre(), test_moyenne_ponderee_apres_fusion(), test_sans_fusion() (+2 more)

### Community 63 - "editing.py"
Cohesion: 0.16
Nodes (11): describe_summary(), _commit_details(), _delete_field_details(), _editing_layers(), get_pending_edits(), _merge_details(), _reference_subset(), request_commit() (+3 more)

### Community 64 - "contrast_ratio"
Cohesion: 0.22
Nodes (5): contrast_ratio(), readable_text_color(), relative_luminance(), test_contraste_extremes(), test_readable_text_color()

### Community 65 - "_finish_detached_job"
Cohesion: 0.22
Nodes (9): DetachedJobOutcome, _detail_text(), _finish_detached_job(), test_outcome_annulation_tardive_conserve_le_repertoire(), test_outcome_details_de_l_erreur_principale_prioritaires(), test_outcome_n_extrait_jamais_un_chemin_du_message(), test_outcome_rejette_les_chemins_non_textuels(), test_outcome_repli_sur_le_resultat() (+1 more)

### Community 66 - "AlgCall"
Cohesion: 0.14
Nodes (14): AlgCall, Pause, run_now(), _spy_manager(), generator(), test_apres_detachement_le_finisseur_n_est_plus_appele(), test_pacer_ne_cede_qu_apres_l_intervalle(), test_run_now() (+6 more)

### Community 67 - "os"
Cohesion: 0.13
Nodes (17): build_zip(), bump_version(), main(), read_metadata(), write_repository(), write_version(), check_python(), ensure_venv() (+9 more)

### Community 68 - "landcover_step_tasks.py"
Cohesion: 0.18
Nodes (9): _absolute_paths(), DelineateLandcover, ExtractLandcoverFeatures, _run_delineation(), _run_features(), _run_preparation(), _run_segmentation(), test_caracteristiques_controle_de_type_incorrect() (+1 more)

### Community 69 - "test_dispatcher.py"
Cohesion: 0.20
Nodes (15): crash(), double(), make(), metier(), _req(), supprimer(), test_confirmation_refusing_with_tool_error_keeps_its_code(), confirm() (+7 more)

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
Cohesion: 0.20
Nodes (20): critical(), fake_remove(), fake_write(), patched(), plugin_env(), pushes(), raises(), test_bridge_stopped_instance_cannot_restart() (+12 more)

### Community 76 - "Règles métier réglementaires"
Cohesion: 0.22
Nodes (5): 2.1 Fichier de configuration des seuils, 2.3 Exclure Natura 2000, 2.4/2.5 Zonages Reunion et Mayotte, 2.6 Pre-diagnostic 100 % deterministe, Phase 2 : Robustesse reglementaire (pre-diagnostic)

### Community 77 - "core/landscape.py"
Cohesion: 0.08
Nodes (22): apply_mapping(), classes_for(), LandscapeClass, merge_nomenclature(), ndvi_deviation(), ndvi_range(), register(), score_match() (+14 more)

### Community 78 - "tools/project_audit.py"
Cohesion: 0.04
Nodes (39): looks_like_mojibake(), detect_territory(), Territory, _overview_extent(), clean_number(), crs_info(), enum_name(), extent_wgs84() (+31 more)

### Community 79 - "pytest"
Cohesion: 0.10
Nodes (31): resolve_output_parent(), validate_rgb_bands(), _alias(), root(), test_aoi_window(), test_aoi_window_outside_raster(), test_block_mean_valid_pixels_only(), test_coarse_window() (+23 more)

### Community 80 - "find_source_file"
Cohesion: 0.13
Nodes (9): find_source_file(), referentials_directory(), Source, sources_for(), _open(), test_fichier_cirad_sous_son_nom_d_origine(), test_find_source_file(), test_find_source_file_dossier_absent() (+1 more)

### Community 81 - "Règles d'architecture"
Cohesion: 0.33
Nodes (4): Bridge protocol v1 (JSON-lines + token), ~/.cynogis/connection.json discovery file, Cynogis (CLAUDE.md working rules), ~/.cynogis/tools_cache.json catalogue cache

### Community 82 - "test_referentials.py"
Cohesion: 0.11
Nodes (20): check_rules(), _covers(), is_agricultural(), map_cirad(), map_feature(), map_ocsge(), _segments(), test_cirad_974_2020_ombre_et_code_inconnu() (+12 more)

### Community 83 - "Adding a tool (@tool decorator, Param, docstring)"
Cohesion: 0.40
Nodes (4): Adding a tool (@tool decorator, Param, docstring), Edit buffer + core/edits.py JOURNAL, core/jobs.py::note warnings from shared helpers, Territory CRS: Reunion EPSG:2975, Mayotte EPSG:4471

### Community 84 - "test_job_lance_pendant_la_confirmation"
Cohesion: 0.13
Nodes (9): boucle(), calcul(), effacer(), erreur_avant(), lecture(), sans_etape(), telechargement(), test_job_lance_pendant_la_confirmation() (+1 more)

### Community 85 - "math"
Cohesion: 0.07
Nodes (31): correlate(), correlation_pairs(), correlation_pvalue(), describe(), describe_categorical(), describe_full(), describe_groups(), interpret_shape() (+23 more)

### Community 86 - "_sources"
Cohesion: 0.20
Nodes (6): bbox_covers(), should_replace_cache(), _bbox_wgs84(), _cached_source(), Source, test_bbox_rules()

### Community 89 - "calculate_field"
Cohesion: 0.19
Nodes (10): begin_edit(), is_shapefile(), add_field(), calculate_field(), _check_count(), delete_features(), delete_field(), _field_limit() (+2 more)

### Community 99 - "protocol.py"
Cohesion: 0.18
Nodes (8): decode_request(), _protocol_error(), Request, _line(), test_decode_invalid(), test_decode_valid(), test_missing_token_is_unauthorized(), test_response_encode_has_audit_id()

### Community 100 - "test_destroy_confirmation.py"
Cohesion: 0.16
Nodes (8): call(), FakeTimer, state(), test_couche_inconnue_refusee_avant_la_fenetre(), test_provider_en_erreur_quelconque_n_empeche_pas_la_confirmation(), test_provider_sain_ouvre_la_confirmation_et_refus_donne_permission_denied(), test_tool_error_du_provider_refuse_avant_la_fenetre(), refuse()

### Community 101 - "Phase 1 : Fiabilite des calculs de surface"
Cohesion: 0.29
Nodes (7): 1.1 Tests de surfaces de reference (2975 / 4471), 1.2 Interdire les surfaces en EPSG:4326, 1.4 Surface projetee / surface 3D (MNT), 1.5 Gestion des doubles comptes, 1.6 Validation des geometries en entree, Phase 1 : Fiabilite des calculs de surface, Phase 6 : Donnees de reference locales (MNT, DEAL/PEIGEO, Borbonica)

### Community 102 - "check_surfaces.py"
Cohesion: 0.17
Nodes (6): check_dissolved(), check_site(), check_surface_3d(), square(), synthetic_dem(), utm_scale()

### Community 103 - "Security rules (no bypass, no overwrite, no sensitive species/cadastral data)"
Cohesion: 0.33
Nodes (4): Job response and polling (get_job_status / cancel_job), Permission levels READ / CREATE / MODIFY / DESTROY, run_to_project / save_to_project output pipeline, 3.4 Audit des garde-fous

### Community 104 - "Phase 3 : Tracabilite et confidentialite"
Cohesion: 0.50
Nodes (4): 1.3 Methode plane ou ellipsoidale documentee, 3.1 Encart de tracabilite automatique, 3.2/3.3 Donnees sensibles et filtrage RGPD, Phase 3 : Tracabilite et confidentialite

### Community 105 - "BridgeError"
Cohesion: 0.14
Nodes (8): main(), BridgeError, QgisBridgeClient, FakeClient, test_client_reponse_illisible(), scenario(), test_wait_job_delai_depasse(), test_wait_job_interroge_jusqu_au_resultat()

### Community 107 - "regulatory_prescan"
Cohesion: 0.18
Nodes (8): cache_matches(), cache_meta(), for_territory(), _inpn(), service_label(), Zoning, test_cache_meta_roundtrip_and_matching(), test_par_territoire()

### Community 108 - "ToolResult"
Cohesion: 0.06
Nodes (36): ToolResult, clean_name(), unique_path(), to_float(), export_atlas_pdf(), expression_context(), get_layer(), prepare_expression() (+28 more)

### Community 109 - "Recorder"
Cohesion: 0.14
Nodes (6): Recorder, test_double_annulation_tardive_apres_99(), test_double_slic_annule_puis_echoue(), test_double_slic_demande_l_annulation(), test_real_annulation_a_99_supprime_le_temporaire(), test_real_controle_sequence_exacte()

### Community 110 - "BridgeServer"
Cohesion: 0.11
Nodes (5): Response, BridgeServer, finish(), collecting(), render_notes()

### Community 111 - "simplify_landcover"
Cohesion: 0.16
Nodes (7): _created(), _noded_copy(), _pixel_size(), _read_units(), _require_algorithms(), simplify_landcover(), _validate()

### Community 113 - "_prepare"
Cohesion: 0.18
Nodes (9): case(), islands(), _islands_mask(), _prepare(), sample(), _texture(), _chain(), sample() (+1 more)

### Community 114 - "_status"
Cohesion: 0.26
Nodes (11): _detached(), _outcome(), finisher(), _status(), test_i1_diagnostic_avec_statut_inattendu(), test_i1_echec_jamais_declasse_ni_code_inconnu_rejete(), test_i1_erreur_technique_apres_detachement(), test_i1_interrogations_repetees_stables() (+3 more)

### Community 115 - "_segmentation_manager"
Cohesion: 0.16
Nodes (14): _segment_step(), _segmentation_manager(), generator(), test_segment_annulation_attend_le_callback_et_reste_idempotente(), test_segment_annulation_depuis_qgis_sans_demande(), test_segment_annulation_tardive_conserve_la_sortie(), test_segment_detachee_erreur_technique_reste_un_echec(), segmentation_test() (+6 more)

### Community 117 - "core/terrain.py"
Cohesion: 0.09
Nodes (19): altitude_band(), aspect_sector(), degrees_to_percent(), distribution(), parse_bands(), percent_to_degrees(), reclass_table(), slope_class() (+11 more)

### Community 118 - "render_map"
Cohesion: 0.18
Nodes (3): render_map(), _overview_map(), _project_facts()

### Community 119 - "to_json_value"
Cohesion: 0.07
Nodes (16): is_sensitive_field(), mask_sensitive(), sensitive_fields(), to_json_value(), _geometry_repr(), get_features(), get_field_values(), select_features() (+8 more)

### Community 120 - "Zoning"
Cohesion: 0.18
Nodes (6): cache_paths(), cache_root(), read_cache_meta(), _only_fields(), _write_cache(), test_cache_root_env_override()

### Community 121 - "_Sampler"
Cohesion: 0.25
Nodes (3): _Sampler, _segment(), _systematic()

### Community 122 - "audit.py"
Cohesion: 0.36
Nodes (4): _truncate(), test_destroy_params_never_truncated(), test_long_params_truncated(), test_writes_jsonl_and_filters()

### Community 123 - "get_palette"
Cohesion: 0.22
Nodes (6): all_palettes(), get_palette(), load_user_palettes(), test_get_palette_etiree(), test_get_palette_inconnue(), test_load_user_palettes_ignore_les_erreurs()

### Community 124 - "ToolError"
Cohesion: 0.05
Nodes (36): ErrorCode, ToolError, get_class(), _from_template(), crs_from_text(), get_raster_layer(), require_field(), require_projected() (+28 more)

### Community 125 - "test_oracle_on_several_small_grids"
Cohesion: 0.28
Nodes (8): assert_invariants(), assert_matches_oracle(), oracle(), _random_case(), test_oracle_on_blocky_labels_resembling_segments(), test_oracle_on_several_small_grids(), test_output_is_deterministic(), test_python_oracle_itself_on_hand_case()

### Community 126 - "make_confirmer"
Cohesion: 0.25
Nodes (4): build_details(), make_confirmer(), confirm(), approve()

### Community 127 - "landcover_cleanup.py"
Cohesion: 0.05
Nodes (51): children_first(), describe(), _is_link(), layers_inside(), OutputRun, _parents(), refusal(), _resolved() (+43 more)

### Community 128 - "refresh_layer"
Cohesion: 0.18
Nodes (6): field_type_name(), geometry_from_wkt(), layer_field_types(), refresh_layer(), wkt_to_layer_crs(), add_features()

### Community 130 - "Provenance"
Cohesion: 0.16
Nodes (10): age_days(), describe_sources(), freshness(), prescan_sections(), Provenance, provenance_from_data(), test_age_never_negative_and_tolerates_garbage(), test_describe_multiple_sources_and_missing() (+2 more)

### Community 133 - "delineate.py"
Cohesion: 0.10
Nodes (16): landcover_control(), _load_features(), persist_delineation(), _snapshot(), unit_ndvi_means(), merge_segments(), MergeResult, _check_tables() (+8 more)

### Community 134 - "check_geometries"
Cohesion: 0.29
Nodes (3): check_geometries(), _error_kind(), geometry_report()

### Community 135 - "test_landcover_delineation.py"
Cohesion: 0.29
Nodes (4): test_annulation_specifique(), test_config_bornes_acceptees(), test_config_refusee(), test_doctests_des_caracteristiques_d_objets()

### Community 137 - "json"
Cohesion: 0.14
Nodes (12): new_token(), remove_connection_file(), write_connection_file(), remove_and_release_connection(), bootstrap(), build_bundle(), command(), _fail() (+4 more)

### Community 138 - "test_landcover_persist.py"
Cohesion: 0.06
Nodes (46): _altered_reread(), _edit_manifest(), _failing_close(), _keep(), _kernel(), _manifest(), _other_crs(), _read_segments() (+38 more)

### Community 140 - "list_style_options"
Cohesion: 0.29
Nodes (4): describe_palettes(), describe_options(), list_style_options(), test_describe_options_contenu()

### Community 142 - "format_number"
Cohesion: 0.33
Nodes (4): format_number(), range_labels(), test_format_number_francais(), test_range_labels()

### Community 144 - "execute_pyqgis"
Cohesion: 0.06
Nodes (14): blocking_calls(), risky_names(), _as_generator(), _details(), execute_pyqgis(), _failure(), _fetch(), _run_algorithm() (+6 more)

### Community 145 - "test_double_nettoyage_impossible_apres_annulation"
Cohesion: 0.33
Nodes (4): _failing_write(), test_double_nettoyage_impossible_apres_annulation(), test_double_rmtree_en_echec(), blocked()

### Community 146 - "assess"
Cohesion: 0.40
Nodes (3): assess(), zoning_state(), test_pre_diagnostic()

## Knowledge Gaps
- **40 isolated node(s):** `cynogis-server`, `metadata.txt (Cynogis Reunion-Mayotte 0.1.0)`, `1.2 Interdire les surfaces en EPSG:4326`, `1.5 Gestion des doubles comptes`, `1.6 Validation des geometries en entree` (+35 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1154 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **32 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ToolError` connect `ToolError` to `refresh_layer`, `tools/webservices.py`, `common.py`, `test_delineate_landcover_tool.py`, `check_geometries`, `test_landcover_segmentation_task.py`, `execute_pyqgis`, `get_vector_layer`, `feature_request`, `JobManager`, `test_jobs.py`, `FakeExecutor`, `ProcessingExecutor`, `test_landcover_task_finished.py`, `select_ids`, `Schéma des paramètres`, `test_detached_landcover_task.py`, `test_prepare_landcover_tool.py`, `test_landcover_guard.py`, `test_evaluate_landcover_tool.py`, `Dispatcher`, `tasks.py`, `editing.py`, `_finish_detached_job`, `AlgCall`, `test_dispatcher.py`, `plugin_env`, `tools/project_audit.py`, `find_source_file`, `test_job_lance_pendant_la_confirmation`, `_FetchTask`, `calculate_field`, `protocol.py`, `test_destroy_confirmation.py`, `ToolResult`, `BridgeServer`, `simplify_landcover`, `_status`, `render_map`, `to_json_value`, `make_confirmer`, `landcover_cleanup.py`?**
  _High betweenness centrality (0.106) - this node is a cross-community bridge._
- **Are the 121 inferred relationships involving `ToolError` (e.g. with `Response` and `BridgeServer`) actually correct?**
  _`ToolError` has 121 INFERRED edges - model-reasoned connections that need verification._
- **What connects `cynogis-server`, `metadata.txt (Cynogis Reunion-Mayotte 0.1.0)`, `1.2 Interdire les surfaces en EPSG:4326` to the rest of the system?**
  _40 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `tools/webservices.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05350140056022409 - nodes in this community are weakly interconnected._
- **Why does `ErrorCode` connect `ToolError` to `refresh_layer`, `tools/webservices.py`, `common.py`, `test_delineate_landcover_tool.py`, `check_geometries`, `test_landcover_segmentation_task.py`, `execute_pyqgis`, `get_vector_layer`, `feature_request`, `JobManager`, `test_jobs.py`, `FakeExecutor`, `ProcessingExecutor`, `test_landcover_task_finished.py`, `select_ids`, `Schéma des paramètres`, `test_detached_landcover_task.py`, `test_prepare_landcover_tool.py`, `test_landcover_guard.py`, `Dispatcher`, `tasks.py`, `editing.py`, `_finish_detached_job`, `AlgCall`, `test_dispatcher.py`, `plugin_env`, `tools/project_audit.py`, `find_source_file`, `test_job_lance_pendant_la_confirmation`, `_FetchTask`, `calculate_field`, `protocol.py`, `test_destroy_confirmation.py`, `ToolResult`, `BridgeServer`, `simplify_landcover`, `_status`, `_segmentation_manager`, `render_map`, `to_json_value`, `landcover_cleanup.py`?**
  _High betweenness centrality (0.064) - this node is a cross-community bridge._
- **Are the 181 inferred relationships involving `ErrorCode` (e.g. with `decode_request()` and `_protocol_error()`) actually correct?**
  _`ErrorCode` has 181 INFERRED edges - model-reasoned connections that need verification._
- **Should `report.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10967741935483871 - nodes in this community are weakly interconnected._