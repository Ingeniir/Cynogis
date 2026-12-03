# Graph Report - cynogis  (2026-11-27)

## Corpus Check
- 183 files · ~155,354 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 3)

## Summary
- 3299 nodes · 9780 edges · 141 communities (117 shown, 24 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 975 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e16080ff`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- BridgeError
- tools/webservices.py
- report.py
- dispatcher.py
- test_delineate_landcover_tool.py
- test_landcover_prepare.py
- landcover_classify.py
- Métriques paysagères
- Documentation projet
- test_fields.py
- test_persist_features.py
- test_landcover_segmentation_task.py
- numpy
- collections_abc
- Coefficients de surface
- colors.py
- CynogisPlugin
- geometry_kind
- tools/terrain.py
- ToolError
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
- pyqgis.py
- test_object_features.py
- test_landscape.py
- core/taxref.py
- Résolution des recouvrements
- allocate
- ProcessingExecutor
- Catalogue d'algorithmes
- test_landcover_task_finished.py
- core/landcover_quality.py
- open_table
- Historique des styles
- persist.py
- HABREF
- Tests de style
- core/stakes.py
- bbox_covers
- Schéma des paramètres
- logging
- _rewrite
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
- classes_for
- contrast_ratio
- _finish_detached_job
- AlgCall
- json
- landcover_step_tasks.py
- test_real_task_release_failure_keeps_guard_busy
- dataclasses
- test_connection.py
- app.py
- BridgeResult
- Guide d'installation
- plugin_env
- Règles métier réglementaires
- core/landscape.py
- common.py
- pytest
- mentions_natura2000
- Règles d'architecture
- test_referentials.py
- Adding a tool (@tool decorator, Param, docstring)
- test_jobs.py
- math
- _sources
- Any
- Commandes de dev
- client.py
- Métadonnées plugin
- Liste blanche algorithmes
- Débogage
- Fin de tâche graphify
- Venv vs Python QGIS
- Compatibilité Qt
- Fichiers locaux
- cynogis-server
- segment.py
- Phase 1 : Fiabilite des calculs de surface
- check_surface_3d
- Security rules (no bypass, no overwrite, no sensitive species/cadastral data)
- Phase 3 : Tracabilite et confidentialite
- BridgeError
- install.ps1
- regulatory_prescan
- ToolResult
- Recorder
- BridgeServer
- export_table
- Iface
- normalize
- _status
- _segmentation_manager
- resolve.py
- core/terrain.py
- PreparationConfig
- require_field
- Zoning
- _Sampler
- run_algorithm
- units.py
- ErrorCode
- RefusingTaskManager
- describe
- acquire_landcover_guard
- feature_request
- FakeBridgeServer
- Provenance
- TaskExecutor
- _pyqgis_abi.py
- delineate.py
- get_project_info
- test_sensitive
- pathlib
- test_landcover_persist.py
- execute_pyqgis

## God Nodes (most connected - your core abstractions)
1. `ToolError` - 242 edges
2. `ErrorCode` - 219 edges
3. `ToolResult` - 114 edges
4. `get_vector_layer()` - 105 edges
5. `feature_request()` - 75 edges
6. `geometry_kind()` - 62 edges
7. `Level` - 58 edges
8. `require_field()` - 58 edges
9. `to_json_value()` - 55 edges
10. `distance_area()` - 55 edges

## Surprising Connections (you probably didn't know these)
- `test_response_encode_job_id()` --uses--> `Response`  [INFERRED]
  tests/unit/test_jobs.py → plugin/cynogis/bridge/protocol.py
- `test_config_bornes_acceptees()` --uses--> `DelineationConfig`  [INFERRED]
  tests/unit/test_landcover_delineation.py → plugin/cynogis/core/landcover.py
- `test_annulation_reconnue_par_les_jobs()` --uses--> `LandcoverCancelledError`  [INFERRED]
  tests/unit/test_landcover_execution.py → plugin/cynogis/core/landcover_execution.py
- `test_describe_empty_and_single()` --calls--> `describe()`  [INFERRED]
  tests/unit/test_stats.py → plugin/cynogis/core/stats.py
- `test_history_pop_vide()` --uses--> `StyleHistory`  [INFERRED]
  tests/unit/test_style.py → plugin/cynogis/core/stylehistory.py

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

## Communities (141 total, 24 thin omitted)

### Community 0 - "BridgeError"
Cohesion: 0.22
Nodes (10): install_client(), ScriptedClient, test_bridge_failure_does_not_confirm_stop(), test_cancel_waits_for_final_confirmation(), test_cleanup_error_is_not_reported_as_clean_cancellation(), test_job_completed_before_cancellation_took_effect(), test_late_cancellation_preserves_output_details(), test_timeout_preserves_cleanup_error_without_claiming_cancellation() (+2 more)

### Community 1 - "tools/webservices.py"
Cohesion: 0.07
Nodes (42): is_natura2000_layer(), capabilities_url(), catalog(), check_url(), _child_text(), _children_text(), choose_crs(), _crs_list() (+34 more)

### Community 2 - "report.py"
Cohesion: 0.10
Nodes (22): build_html(), build_markdown(), _escape_cell(), _image_src(), normalize_sections(), normalize_table(), table_to_rows(), _project_target() (+14 more)

### Community 3 - "dispatcher.py"
Cohesion: 0.13
Nodes (9): render_notes(), run_now(), Level, tool(), decorator(), Cynogis Plugin Icon (icon.svg), Green Map Location Pin, layer_kind() (+1 more)

### Community 4 - "test_delineate_landcover_tool.py"
Cohesion: 0.11
Nodes (33): abort_test_process(), capturing_engine(), engine(), controlled_engine(), Env, environment(), final_response(), done() (+25 more)

### Community 5 - "test_landcover_prepare.py"
Cohesion: 0.10
Nodes (35): _crs(), _DuckControl, _read(), _rectangle(), _rgbi(), _run(), sample(), test_already_cancelled_preparation_creates_no_output() (+27 more)

### Community 6 - "landcover_classify.py"
Cohesion: 0.12
Nodes (16): classify(), _code(), Condition, load_rules(), _number(), parse_rules(), Rule, Rules (+8 more)

### Community 7 - "Métriques paysagères"
Cohesion: 0.06
Nodes (34): circularity(), division_index(), dominance(), edge_density(), effective_mesh_size(), elongation(), fractal_dimension(), interpret_metrics() (+26 more)

### Community 8 - "Documentation projet"
Cohesion: 0.05
Nodes (49): Alignement de version (0.1.0, build_plugin --bump, test_version), Architecture deux processus (serveur MCP + plugin QGIS via pont TCP), Catalogue des outils (105 + 4 internes), Catalogue d'outils relayé et cache tools_cache.json, Compatibilité QGIS 3.38+ (Qt5) et 4.x (Qt6) via compat.py, Confidentialité : masquage des champs sensibles (privacy.py), Confirmation humaine DESTROY (register_detail_provider), ~/.cynogis/connection.json (découverte du pont) (+41 more)

### Community 9 - "test_fields.py"
Cohesion: 0.05
Nodes (33): coerce_record(), coerce_value(), FieldType, _parse_date(), resolve_type(), sanitize_field_name(), truncate_field_names(), export_plan() (+25 more)

### Community 10 - "test_persist_features.py"
Cohesion: 0.09
Nodes (24): case(), islands(), _prepare(), sample(), _texture(), _altered_reread(), _chain(), _failing_replace() (+16 more)

### Community 11 - "test_landcover_segmentation_task.py"
Cohesion: 0.10
Nodes (39): _abort(), _aoi_wkb(), _blocking(), controlled_until_cancelled(), expect_busy(), guard_free(), isolated(), make_sample() (+31 more)

### Community 12 - "numpy"
Cohesion: 0.13
Nodes (15): coarse_window(), validate_nir_band(), _aoi_geometry(), _aoi_mask(), _check(), _dataset(), _json_number(), prepare_native_inputs() (+7 more)

### Community 13 - "collections_abc"
Cohesion: 0.09
Nodes (4): to_ascii(), Rule, companion_paths(), Territory

### Community 14 - "Coefficients de surface"
Cohesion: 0.09
Nodes (26): CoefficientSpec, compute_all(), coverage_ratio(), density(), floor_area_ratio(), footprint_ratio(), interpret(), _key() (+18 more)

### Community 15 - "colors.py"
Cohesion: 0.10
Nodes (18): darken(), distinct_colors(), interpolate_ramp(), lighten(), mix(), parse_color(), to_hex(), to_rgba_string() (+10 more)

### Community 16 - "CynogisPlugin"
Cohesion: 0.11
Nodes (6): remove_connection_file(), classFactory(), CynogisPlugin, remove_and_release_connection(), spin(), test_real_socket_cycle_on_ephemeral_port()

### Community 17 - "geometry_kind"
Cohesion: 0.07
Nodes (29): get_class(), area_m2(), area_method(), dissolved_areas(), distance_area(), geometry_kind(), length_m(), overlap_warning() (+21 more)

### Community 18 - "tools/terrain.py"
Cohesion: 0.11
Nodes (15): unique_field_name(), classify_slope(), _clean(), derive_terrain(), elevation_sample(), _flow_accumulation(), list_slope_classes(), _metric_raster() (+7 more)

### Community 19 - "ToolError"
Cohesion: 0.06
Nodes (30): ToolError, Pacer, add_to_memory(), iter_geometries(), make_field(), polygon_parts(), _write_csv(), write_table() (+22 more)

### Community 20 - "JobManager"
Cohesion: 0.10
Nodes (4): collecting(), Executor, Job, JobManager

### Community 21 - "test_jobs.py"
Cohesion: 0.15
Nodes (25): LandcoverCancelledError, _audited(), make_obia(), _req(), test_annulation_obia_detachee_attend_le_callback_reel(), test_audit_retained_output_for_direct_tool_error(), refuse_structure(), test_audit_retained_output_requires_structured_text() (+17 more)

### Community 22 - "palettes.py"
Cohesion: 0.09
Nodes (16): validate_colors(), all_palettes(), describe_palettes(), get_palette(), landscape_palette(), load_user_palettes(), register_palette(), resolve_colors() (+8 more)

### Community 23 - "core/proximity.py"
Cohesion: 0.14
Nodes (12): distance_matrix(), nearest(), _order_key(), ordered_ring(), setback_status(), test_distance_matrix_cases_absentes(), test_nearest_egalite_reproductible(), test_nearest_k_et_distance_max() (+4 more)

### Community 24 - "test_project_audit.py"
Cohesion: 0.07
Nodes (31): audit(), build_sections(), duplicate_name_findings(), _finding(), layer_findings(), add(), project_findings(), severity_counts() (+23 more)

### Community 25 - "Journal d'édition"
Cohesion: 0.10
Nodes (11): check_batch_size(), EditEntry, EditJournal, journal(), test_check_batch_size(), test_clear_cible(), test_count_for_operations(), test_describe_summary_lisible() (+3 more)

### Community 26 - "test_fielddata.py"
Cohesion: 0.17
Nodes (10): parse_count(), parse_date(), parse_number(), standardize(), suggest_columns(), test_colonnes_kobo(), test_colonnes_terrain(), test_read_csv_point_virgule_cp1252() (+2 more)

### Community 27 - "FakeExecutor"
Cohesion: 0.11
Nodes (8): note(), FakeExecutor, job_invalide(), mesure_invalide(), test_cancel_all_continues_after_one_job_fails(), test_job_lance_pendant_la_confirmation(), confirm(), test_notes_ajoutees_aux_warnings()

### Community 28 - "compute_breaks"
Cohesion: 0.11
Nodes (24): clean_values(), compute_breaks(), _dedupe(), equal_interval(), format_number(), natural_breaks(), pretty_breaks(), quantile_breaks() (+16 more)

### Community 29 - "test_bridge_lifecycle.py"
Cohesion: 0.13
Nodes (11): FakeDispatcher, FakeListener, FakeSocket, make_bridge(), raises(), request_line(), test_bridge_no_dispatch_after_stop_request(), test_bridge_socket_failure_does_not_block_others_and_is_retained() (+3 more)

### Community 30 - "pyqgis.py"
Cohesion: 0.15
Nodes (3): read_csv(), Fetch, register_detail_provider()

### Community 31 - "test_object_features.py"
Cohesion: 0.10
Nodes (35): _adjacency(), extract_object_features(), ObjectFeatures, _pixel_area(), assert_invariants(), assert_matches_oracle(), _FloatSubclass, _IntSubclass (+27 more)

### Community 32 - "test_landscape.py"
Cohesion: 0.21
Nodes (7): score_match(), suggest_mapping(), test_merge_nomenclature_refuse(), test_score_match_exact_et_mot_cle(), test_score_match_mots_entiers(), test_suggest_mapping_reconnait_les_libelles(), test_suggest_mapping_valeurs_inconnues()

### Community 33 - "core/taxref.py"
Cohesion: 0.17
Nodes (11): _columns(), match_taxa(), name_key(), read_statuses(), Statuses, Taxon, listed(), _values() (+3 more)

### Community 34 - "Résolution des recouvrements"
Cohesion: 0.12
Nodes (15): _comparable(), half_plane_corners(), rank_records(), _as_multipolygon(), _closer_parts(), records(), test_egalite_stable(), test_half_plane_centres_confondus() (+7 more)

### Community 35 - "allocate"
Cohesion: 0.25
Nodes (6): allocate(), unit_id(), test_allocation_egale_et_strate_vide(), test_allocation_impossible(), test_allocation_proportionnelle(), test_unit_id()

### Community 36 - "ProcessingExecutor"
Cohesion: 0.18
Nodes (4): _FetchTask, _Handle, ProcessingExecutor, forget()

### Community 37 - "Catalogue d'algorithmes"
Cohesion: 0.16
Nodes (9): AlgorithmSpec, get_spec(), is_allowed(), _matches(), search_algorithms(), test_liste_blanche(), test_recherche_multi_termes(), test_recherche_par_categorie() (+1 more)

### Community 38 - "test_landcover_task_finished.py"
Cohesion: 0.25
Nodes (8): make_task(), Recorder, test_double_compute_and_forget_failures(), test_double_forget_failure_after_cancellation_error(), test_double_forget_failure_after_success(), test_double_forget_failure_with_cancel_flag_only(), test_double_forget_ok_paths_unchanged(), test_double_second_finished_is_ignored()

### Community 39 - "core/landcover_quality.py"
Cohesion: 0.24
Nodes (5): confusion_metrics(), group_of(), test_cas_limites(), test_group_of(), test_matrice_calculee_a_la_main()

### Community 40 - "open_table"
Cohesion: 0.22
Nodes (4): find_file(), open_table(), _sibling(), test_open_table_zip()

### Community 41 - "Historique des styles"
Cohesion: 0.18
Nodes (6): StyleHistory, StyleSnapshot, test_history_derniere_couche(), test_history_ignore_xml_vide(), test_history_profondeur_limitee(), test_history_push_pop()

### Community 42 - "persist.py"
Cohesion: 0.16
Nodes (16): _check(), _dataset(), _diagnostics(), _fingerprints(), _grid(), _load_inputs(), persist_segmentation(), _read_json() (+8 more)

### Community 43 - "HABREF"
Cohesion: 0.17
Nodes (10): correspond(), Habitat, _index(), load_correspondences(), load_typology(), match_habitats(), test_correspondances(), test_load_typology_filtre_la_typologie() (+2 more)

### Community 44 - "Tests de style"
Cohesion: 0.10
Nodes (24): build_categories(), describe_options(), _lookup(), normalize_geometry(), _number(), validate_labels(), validate_symbol(), test_build_categories_couleurs_automatiques() (+16 more)

### Community 45 - "core/stakes.py"
Cohesion: 0.09
Nodes (21): build_table(), compare_variants(), direct_label(), ring_labels(), stake_weight(), Criterion, level_for(), level_number() (+13 more)

### Community 46 - "bbox_covers"
Cohesion: 0.50
Nodes (3): bbox_covers(), should_replace_cache(), test_bbox_rules()

### Community 47 - "Schéma des paramètres"
Cohesion: 0.18
Nodes (11): _check(), object_schema(), Param, _type_ok(), validate_params(), test_decorator_checks(), test_defaults_applied(), test_integer_float_coerced() (+3 more)

### Community 48 - "logging"
Cohesion: 0.18
Nodes (3): QgsLogHandler, setup_logging(), teardown_logging()

### Community 49 - "_rewrite"
Cohesion: 0.18
Nodes (18): _analysis_outside_validity(), _implicit_mask(), _read_bands(), _rewrite(), _rgb_mask_differs(), _rgb_without_photometric(), _set_pixel(), mutate() (+10 more)

### Community 50 - "test_detached_landcover_task.py"
Cohesion: 0.25
Nodes (15): guard_free(), isolated(), make_sample(), patched(), _req(), spin(), start_job(), stop_tasks() (+7 more)

### Community 51 - "Tests zonage"
Cohesion: 0.14
Nodes (8): getfeature_url(), status(), test_freshness(), test_getfeature_url_first_page_has_no_startindex(), test_getfeature_url_pagination_and_cql(), test_read_cache_meta_rejects_bad_files(), test_statut(), test_url_getfeature()

### Community 52 - "test_prepare_landcover_tool.py"
Cohesion: 0.15
Nodes (34): abort_test_process(), environment(), final_response(), done(), make_geotiff(), params(), patched(), _plain() (+26 more)

### Community 53 - "LandcoverControl"
Cohesion: 0.13
Nodes (13): landcover_control(), LandcoverControl, test_annulation_reconnue_par_les_jobs(), test_callback_failure_is_not_hidden(), test_cancellation_before_callback(), test_cancellation_check_failure_is_not_hidden(), test_cancellation_requested_during_callback(), progress() (+5 more)

### Community 54 - "Feuille de route"
Cohesion: 0.13
Nodes (13): Feuille de route Cynogis, Jalons, Phase 0 : Outillage du developpement, Phase 4 : Specificites de Mayotte (Chido, Fani Maore, cadastre), Phase 5 : Modules metier (EEE, ERC, FRAGSTATS, habitats), Phase 0 : Outillage du développement (prérequis), Phase 1 : Fiabilité des calculs de surface (priorité critique), Phase 2 : Robustesse réglementaire (pré-diagnostic) (+5 more)

### Community 55 - "test_landcover_guard.py"
Cohesion: 0.18
Nodes (16): expect_busy(), in_thread(), is_free(), isolated_property(), patched(), step(), test_executor_addtask_refusal_releases_guard(), test_executor_constructor_failure_releases_guard() (+8 more)

### Community 56 - "test_evaluate_landcover_tool.py"
Cohesion: 0.40
Nodes (7): layers(), _run(), _square(), test_matrice_et_accord(), test_niveau_code_et_desaccord(), test_reference_avec_recouvrements_signalee(), test_reference_hors_nomenclature_refusee()

### Community 57 - "test_landcover_segment.py"
Cohesion: 0.11
Nodes (34): segment_rgb(), SlicConfig, assert_contract(), forbidden_slic(), irregular_mask_with_hole(), raises(), random_rgb(), rng() (+26 more)

### Community 58 - "Dispatcher"
Cohesion: 0.09
Nodes (10): Request, AuditLog, Dispatcher, finish(), PermissionPolicy, spec_of(), ToolRegistry, ToolSpec (+2 more)

### Community 59 - "tasks.py"
Cohesion: 0.14
Nodes (3): build_details(), make_confirmer(), confirm()

### Community 60 - "run_cleanup_steps"
Cohesion: 0.12
Nodes (6): run_cleanup_steps(), test_cleanup_accepts_empty_sequence(), test_cleanup_collects_multiple_errors(), test_cleanup_continues_after_failure(), test_cleanup_does_not_swallow_process_interruptions(), test_cleanup_executes_every_step_in_order()

### Community 61 - "test_landcover_delineate.py"
Cohesion: 0.11
Nodes (25): DelineationConfig, _run_features(), _band(), _delineate(), _fields(), Recorder, test_caracteristiques_controle_de_type_incorrect(), test_double_echec_de_vectorisation_nettoie() (+17 more)

### Community 62 - "test_landcover_merge.py"
Cohesion: 0.14
Nodes (12): merge_segments(), MergeResult, _merge(), _tables(), test_arete_inconnue_refusee(), test_egalite_de_couleur_frontiere_la_plus_longue(), test_ilot_isole_conserve(), test_independance_de_l_ordre() (+4 more)

### Community 63 - "classes_for"
Cohesion: 0.20
Nodes (7): classes_for(), validate_codes(), check_rules(), test_classes_for_territoire_inconnu(), test_classes_specifiques_territoire(), test_validate_codes(), test_tables_coherentes_avec_la_nomenclature()

### Community 64 - "contrast_ratio"
Cohesion: 0.22
Nodes (5): contrast_ratio(), readable_text_color(), relative_luminance(), test_contraste_extremes(), test_readable_text_color()

### Community 65 - "_finish_detached_job"
Cohesion: 0.22
Nodes (9): DetachedJobOutcome, _detail_text(), _finish_detached_job(), test_outcome_annulation_tardive_conserve_le_repertoire(), test_outcome_details_de_l_erreur_principale_prioritaires(), test_outcome_n_extrait_jamais_un_chemin_du_message(), test_outcome_rejette_les_chemins_non_textuels(), test_outcome_repli_sur_le_resultat() (+1 more)

### Community 66 - "AlgCall"
Cohesion: 0.13
Nodes (15): AlgCall, Pause, _spy_manager(), generator(), test_apres_detachement_le_finisseur_n_est_plus_appele(), test_echec_de_fermeture_detache_reste_un_echec_technique(), generator(), test_pacer_ne_cede_qu_apres_l_intervalle() (+7 more)

### Community 67 - "json"
Cohesion: 0.05
Nodes (48): decode_request(), _protocol_error(), _truncate(), build_zip(), bump_version(), main(), read_metadata(), write_repository() (+40 more)

### Community 68 - "landcover_step_tasks.py"
Cohesion: 0.07
Nodes (17): _absolute_paths(), DelineateLandcover, ExtractLandcoverFeatures, SegmentLandcover, _build_segmentation_step(), delineate_landcover(), _output_parent(), prepare_landcover_inputs() (+9 more)

### Community 69 - "test_real_task_release_failure_keeps_guard_busy"
Cohesion: 0.25
Nodes (7): isolated_guard(), _obia_job(), patched(), spin(), test_jobmanager_double_finalization_error_fails_job(), test_real_task_release_failure_keeps_guard_busy(), acquire_with_failing_release()

### Community 70 - "dataclasses"
Cohesion: 0.16
Nodes (8): Box, layout_boxes(), page_size(), _build(), _label(), _north_arrow(), test_formats(), test_zones_dans_la_page_sans_chevauchement()

### Community 71 - "test_connection.py"
Cohesion: 0.18
Nodes (11): conn_file(), _deny_unlink(), test_invalid_json_ignored_by_default(), test_invalid_json_raises_in_strict_mode(), test_missing_file_is_accepted(), test_other_instance_file_is_kept(), test_permission_error_on_delete_is_silent_by_default(), test_permission_error_on_delete_raises_in_strict_mode() (+3 more)

### Community 72 - "app.py"
Cohesion: 0.17
Nodes (7): call_tool(), _cancel_and_observe(), _fetch_specs(), list_tools(), _progress_token(), _to_tool(), _wait_job()

### Community 73 - "BridgeResult"
Cohesion: 0.17
Nodes (10): BridgeResult, CatalogClient, FakeClient, test_catalogue_relu_seulement_si_le_pont_change(), test_wait_job_annule_dans_qgis(), scenario(), test_wait_job_delai_depasse(), test_wait_job_interroge_jusqu_au_resultat() (+2 more)

### Community 74 - "Guide d'installation"
Cohesion: 0.22
Nodes (10): scripts/build_plugin.py --bump --repo, Variable CYNOGIS_REFERENTIALS_DIR, cynogis-server.exe, Guide d'installation Cynogis (poste entreprise), Branchement du client MCP (Claude Code, Claude Desktop, Codex), Partage réseau \\SERVEUR\Cynogis (plugins, serveur, referentials), Dépôt QGIS privé (plugins.xml), Tableau de dépannage (QGIS_UNAVAILABLE, BUSY, UNKNOWN…) (+2 more)

### Community 75 - "plugin_env"
Cohesion: 0.17
Nodes (19): critical(), fake_remove(), fake_write(), patched(), plugin_env(), pushes(), RecordingJobs, test_plugin_no_new_bridge_while_previous_cleanup_fails() (+11 more)

### Community 76 - "Règles métier réglementaires"
Cohesion: 0.22
Nodes (5): 2.1 Fichier de configuration des seuils, 2.3 Exclure Natura 2000, 2.4/2.5 Zonages Reunion et Mayotte, 2.6 Pre-diagnostic 100 % deterministe, Phase 2 : Robustesse reglementaire (pre-diagnostic)

### Community 77 - "core/landscape.py"
Cohesion: 0.17
Nodes (7): LandscapeClass, merge_nomenclature(), ndvi_deviation(), ndvi_range(), register(), test_merge_nomenclature_valide(), test_ndvi_controle()

### Community 78 - "common.py"
Cohesion: 0.06
Nodes (36): detect_territory(), _overview_extent(), clean_number(), crs_info(), enum_name(), extent_wgs84(), file_format(), get_layer() (+28 more)

### Community 79 - "pytest"
Cohesion: 0.08
Nodes (35): aoi_window(), resampling_factor(), resolve_output_parent(), validate_rgb_bands(), _alias(), test_annulation_specifique(), test_config_bornes_acceptees(), test_config_refusee() (+27 more)

### Community 80 - "mentions_natura2000"
Cohesion: 0.31
Nodes (5): mentions_natura2000(), test_detect(), test_is_natura2000_layer(), test_mentions_natura2000(), test_natura2000_absent_du_code()

### Community 81 - "Règles d'architecture"
Cohesion: 0.33
Nodes (4): Bridge protocol v1 (JSON-lines + token), ~/.cynogis/connection.json discovery file, Cynogis (CLAUDE.md working rules), ~/.cynogis/tools_cache.json catalogue cache

### Community 82 - "test_referentials.py"
Cohesion: 0.07
Nodes (28): _covers(), find_source_file(), is_agricultural(), map_cirad(), map_feature(), map_ocsge(), referentials_directory(), _segments() (+20 more)

### Community 83 - "Adding a tool (@tool decorator, Param, docstring)"
Cohesion: 0.40
Nodes (4): Adding a tool (@tool decorator, Param, docstring), Edit buffer + core/edits.py JOURNAL, core/jobs.py::note warnings from shared helpers, Territory CRS: Reunion EPSG:2975, Mayotte EPSG:4471

### Community 84 - "test_jobs.py"
Cohesion: 0.11
Nodes (23): boucle(), calcul(), effacer(), erreur_avant(), lecture(), make(), sans_etape(), telechargement() (+15 more)

### Community 85 - "math"
Cohesion: 0.09
Nodes (26): correlate(), correlation_pairs(), correlation_pvalue(), describe(), describe_categorical(), describe_full(), interpret_shape(), kurtosis() (+18 more)

### Community 86 - "_sources"
Cohesion: 0.22
Nodes (6): service_label(), _bbox_wgs84(), _cached_source(), Source, _sources(), _wfs_features()

### Community 87 - "Any"
Cohesion: 0.25
Nodes (3): _input_layers(), _needs_main_thread(), _take_layers()

### Community 99 - "segment.py"
Cohesion: 0.25
Nodes (3): _masked_gaussian(), _positive_float(), test_masked_gaussian_ignore_l_exterieur_et_conserve_une_couleur_uniforme()

### Community 101 - "Phase 1 : Fiabilite des calculs de surface"
Cohesion: 0.29
Nodes (7): 1.1 Tests de surfaces de reference (2975 / 4471), 1.2 Interdire les surfaces en EPSG:4326, 1.4 Surface projetee / surface 3D (MNT), 1.5 Gestion des doubles comptes, 1.6 Validation des geometries en entree, Phase 1 : Fiabilite des calculs de surface, Phase 6 : Donnees de reference locales (MNT, DEAL/PEIGEO, Borbonica)

### Community 102 - "check_surface_3d"
Cohesion: 0.29
Nodes (3): check_surface_3d(), square(), synthetic_dem()

### Community 103 - "Security rules (no bypass, no overwrite, no sensitive species/cadastral data)"
Cohesion: 0.33
Nodes (4): Job response and polling (get_job_status / cancel_job), Permission levels READ / CREATE / MODIFY / DESTROY, run_to_project / save_to_project output pipeline, 3.4 Audit des garde-fous

### Community 104 - "Phase 3 : Tracabilite et confidentialite"
Cohesion: 0.50
Nodes (4): 1.3 Methode plane ou ellipsoidale documentee, 3.1 Encart de tracabilite automatique, 3.2/3.3 Donnees sensibles et filtrage RGPD, Phase 3 : Tracabilite et confidentialite

### Community 105 - "BridgeError"
Cohesion: 0.26
Nodes (5): main(), BridgeError, QgisBridgeClient, test_client_reponse_illisible(), scenario()

### Community 107 - "regulatory_prescan"
Cohesion: 0.15
Nodes (8): assess(), cache_matches(), for_territory(), _inpn(), Zoning, zoning_state(), regulatory_prescan(), test_par_territoire()

### Community 108 - "ToolResult"
Cohesion: 0.05
Nodes (61): ToolResult, describe_summary(), clean_name(), to_float(), begin_edit(), get_vector_layer(), is_shapefile(), refresh_layer() (+53 more)

### Community 109 - "Recorder"
Cohesion: 0.14
Nodes (6): Recorder, test_double_annulation_tardive_apres_99(), test_double_slic_annule_puis_echoue(), test_double_slic_demande_l_annulation(), test_real_annulation_a_99_supprime_le_temporaire(), test_real_controle_sequence_exacte()

### Community 111 - "export_table"
Cohesion: 0.25
Nodes (3): export_map_image(), export_table(), save_project()

### Community 113 - "normalize"
Cohesion: 0.22
Nodes (6): apply_mapping(), normalize(), test_apply_mapping_insensible_aux_accents(), test_clean_name(), test_normalize(), test_unique_path_never_overwrites()

### Community 114 - "_status"
Cohesion: 0.26
Nodes (11): _detached(), _outcome(), finisher(), _status(), test_i1_diagnostic_avec_statut_inattendu(), test_i1_echec_jamais_declasse_ni_code_inconnu_rejete(), test_i1_erreur_technique_apres_detachement(), test_i1_interrogations_repetees_stables() (+3 more)

### Community 115 - "_segmentation_manager"
Cohesion: 0.15
Nodes (15): _segment_step(), _segmentation_manager(), generator(), test_i1_reponse_finale_inconnue(), test_segment_annulation_attend_le_callback_et_reste_idempotente(), test_segment_annulation_depuis_qgis_sans_demande(), test_segment_annulation_tardive_conserve_la_sortie(), test_segment_detachee_erreur_technique_reste_un_echec() (+7 more)

### Community 117 - "core/terrain.py"
Cohesion: 0.09
Nodes (19): altitude_band(), aspect_sector(), degrees_to_percent(), distribution(), parse_bands(), percent_to_degrees(), reclass_table(), slope_class() (+11 more)

### Community 118 - "PreparationConfig"
Cohesion: 0.13
Nodes (15): PrepareLandcover, PreparationConfig, _validate_number(), _build_preparation_step(), _read_aoi_geometry(), _crs_wkt(), expect_busy_start(), make_obia_dispatcher() (+7 more)

### Community 119 - "require_field"
Cohesion: 0.05
Nodes (32): is_sensitive_field(), mask_sensitive(), sensitive_fields(), compute_coefficients(), _geometries(), landscape_metrics(), list_coefficients(), _load_zones() (+24 more)

### Community 120 - "Zoning"
Cohesion: 0.16
Nodes (8): cache_meta(), cache_paths(), cache_root(), read_cache_meta(), _only_fields(), _write_cache(), test_cache_meta_roundtrip_and_matching(), test_cache_root_env_override()

### Community 121 - "_Sampler"
Cohesion: 0.21
Nodes (4): _cut(), _Sampler, _segment(), _systematic()

### Community 122 - "run_algorithm"
Cohesion: 0.22
Nodes (4): _allowed(), describe_algorithm(), list_algorithms(), run_algorithm()

### Community 123 - "units.py"
Cohesion: 0.47
Nodes (3): convert_area(), test_conversions(), test_unknown_unit()

### Community 124 - "ErrorCode"
Cohesion: 0.07
Nodes (21): ErrorCode, unique_path(), looks_like_mojibake(), export_atlas_pdf(), _from_template(), crs_from_text(), geometry_from_wkt(), layer_field_types() (+13 more)

### Community 126 - "describe"
Cohesion: 0.22
Nodes (5): describe_groups(), test_describe_basic(), test_describe_empty_and_single(), test_groups_sorted_by_sum(), test_to_float()

### Community 127 - "acquire_landcover_guard"
Cohesion: 0.50
Nodes (3): acquire_landcover_guard(), release(), _application()

### Community 128 - "feature_request"
Cohesion: 0.08
Nodes (17): convert_length(), expression_context(), feature_request(), prepare_expression(), _collect(), count_observations(), distance_layer(), _distance_m() (+9 more)

### Community 130 - "Provenance"
Cohesion: 0.15
Nodes (11): age_days(), describe_sources(), freshness(), prescan_sections(), Provenance, provenance_from_data(), test_age_never_negative_and_tolerates_garbage(), test_describe_multiple_sources_and_missing() (+3 more)

### Community 132 - "_pyqgis_abi.py"
Cohesion: 0.18
Nodes (4): column_key(), foreign_pyqgis_reason(), skip_if_foreign_pyqgis(), test_versions_aligned()

### Community 133 - "delineate.py"
Cohesion: 0.16
Nodes (12): _load_features(), persist_delineation(), _snapshot(), unit_ndvi_means(), _write_units(), _check_tables(), _directory(), persist_object_features() (+4 more)

### Community 138 - "test_landcover_persist.py"
Cohesion: 0.06
Nodes (47): _altered_reread(), _edit_manifest(), _failing_close(), _failing_replace(), _failing_write(), _islands_mask(), _keep(), _kernel() (+39 more)

### Community 144 - "execute_pyqgis"
Cohesion: 0.09
Nodes (11): blocking_calls(), risky_names(), _as_generator(), _details(), execute_pyqgis(), _failure(), _fetch(), _run_algorithm() (+3 more)

## Knowledge Gaps
- **40 isolated node(s):** `cynogis-server`, `metadata.txt (Cynogis Reunion-Mayotte 0.1.0)`, `1.2 Interdire les surfaces en EPSG:4326`, `1.5 Gestion des doubles comptes`, `1.6 Validation des geometries en entree` (+35 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1060 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **24 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ToolError` connect `ToolError` to `feature_request`, `tools/webservices.py`, `report.py`, `dispatcher.py`, `test_delineate_landcover_tool.py`, `test_landcover_segmentation_task.py`, `execute_pyqgis`, `geometry_kind`, `tools/terrain.py`, `JobManager`, `test_jobs.py`, `test_project_audit.py`, `FakeExecutor`, `pyqgis.py`, `ProcessingExecutor`, `Schéma des paramètres`, `logging`, `test_prepare_landcover_tool.py`, `test_landcover_guard.py`, `test_evaluate_landcover_tool.py`, `Dispatcher`, `tasks.py`, `_finish_detached_job`, `AlgCall`, `json`, `landcover_step_tasks.py`, `test_real_task_release_failure_keeps_guard_busy`, `dataclasses`, `plugin_env`, `common.py`, `test_referentials.py`, `test_jobs.py`, `_sources`, `ToolResult`, `BridgeServer`, `export_table`, `_status`, `_segmentation_manager`, `PreparationConfig`, `require_field`, `run_algorithm`, `ErrorCode`, `acquire_landcover_guard`?**
  _High betweenness centrality (0.102) - this node is a cross-community bridge._
- **Are the 117 inferred relationships involving `ToolError` (e.g. with `Response` and `BridgeServer`) actually correct?**
  _`ToolError` has 117 INFERRED edges - model-reasoned connections that need verification._
- **What connects `cynogis-server`, `metadata.txt (Cynogis Reunion-Mayotte 0.1.0)`, `1.2 Interdire les surfaces en EPSG:4326` to the rest of the system?**
  _40 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `tools/webservices.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06659056316590563 - nodes in this community are weakly interconnected._
- **Why does `ErrorCode` connect `ErrorCode` to `feature_request`, `tools/webservices.py`, `report.py`, `dispatcher.py`, `test_delineate_landcover_tool.py`, `test_landcover_segmentation_task.py`, `execute_pyqgis`, `geometry_kind`, `tools/terrain.py`, `ToolError`, `JobManager`, `test_jobs.py`, `test_project_audit.py`, `FakeExecutor`, `pyqgis.py`, `ProcessingExecutor`, `Schéma des paramètres`, `logging`, `test_prepare_landcover_tool.py`, `test_landcover_guard.py`, `Dispatcher`, `tasks.py`, `_finish_detached_job`, `AlgCall`, `json`, `landcover_step_tasks.py`, `test_real_task_release_failure_keeps_guard_busy`, `dataclasses`, `plugin_env`, `common.py`, `test_referentials.py`, `test_jobs.py`, `ToolResult`, `BridgeServer`, `export_table`, `_status`, `_segmentation_manager`, `PreparationConfig`, `require_field`, `run_algorithm`, `acquire_landcover_guard`?**
  _High betweenness centrality (0.077) - this node is a cross-community bridge._
- **Are the 175 inferred relationships involving `ErrorCode` (e.g. with `decode_request()` and `_protocol_error()`) actually correct?**
  _`ErrorCode` has 175 INFERRED edges - model-reasoned connections that need verification._
- **Should `report.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09523809523809523 - nodes in this community are weakly interconnected._