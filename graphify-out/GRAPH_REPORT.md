# Graph Report - cynogis  (2026-12-03)

## Corpus Check
- 203 files · ~176,779 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 4 file(s) not represented in the graph (top: (none) 3, .csv 1)

## Summary
- 3743 nodes · 11092 edges · 163 communities (134 shown, 29 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 1051 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `987ef3cf`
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
- geometry_kind
- Historique des styles
- persist.py
- HABREF
- Tests de style
- core/stakes.py
- get_vector_layer
- Schéma des paramètres
- logging
- dataclasses
- fields.py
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
- tools/zoning.py
- contrast_ratio
- _finish_detached_job
- test_landcover_sampling_tool.py
- describe
- landcover_step_tasks.py
- test_dispatcher.py
- dataclasses
- test_connection.py
- app.py
- test_job_lance_pendant_la_confirmation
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
- math
- math
- bbox_covers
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
- apply_graduated_style
- Recorder
- BridgeServer
- delineate.py
- Iface
- tools/landcover.py
- _status
- _segmentation_manager
- AlgCall
- core/terrain.py
- landcover_outputs.py
- test_detached_landcover_task.py
- Zoning
- _Sampler
- audit.py
- get_palette
- ToolError
- re
- make_confirmer
- os
- sys
- FakeBridgeServer
- Provenance
- _rewrite
- _prepare
- hashlib
- correlation_matrix
- core/impacts.py
- elevation_sample
- run_qgis_integration.py
- test_landcover_persist.py
- list_style_options
- PreparationConfig
- format_number
- landcover_cleanup.py
- execute_pyqgis
- TaskExecutor
- assess
- list_coefficients
- RecordingJobs
- re
- run_algorithm
- TempRoot
- CatalogClient
- delineate_landcover
- Pause
- Env
- Env
- status
- _sibling

## God Nodes (most connected - your core abstractions)
1. `ToolError` - 265 edges
2. `ErrorCode` - 236 edges
3. `ToolResult` - 120 edges
4. `get_vector_layer()` - 110 edges
5. `feature_request()` - 78 edges
6. `geometry_kind()` - 65 edges
7. `require_field()` - 63 edges
8. `Level` - 61 edges
9. `to_json_value()` - 60 edges
10. `distance_area()` - 60 edges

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
- 3-file cycle: `plugin/cynogis/__init__.py -> plugin/cynogis/plugin.py -> plugin/cynogis/tools/landcover_sampling.py -> plugin/cynogis/__init__.py`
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

## Communities (163 total, 29 thin omitted)

### Community 0 - "BridgeError"
Cohesion: 0.14
Nodes (18): BridgeResult, FakeClient, test_wait_job_annule_dans_qgis(), scenario(), test_wait_job_delai_depasse(), test_wait_job_interroge_jusqu_au_resultat(), install_client(), ScriptedClient (+10 more)

### Community 1 - "tools/webservices.py"
Cohesion: 0.06
Nodes (47): is_natura2000_layer(), mentions_natura2000(), capabilities_url(), catalog(), check_url(), _child_text(), _children_text(), choose_crs() (+39 more)

### Community 2 - "report.py"
Cohesion: 0.11
Nodes (20): build_html(), build_markdown(), _escape_cell(), _image_src(), normalize_sections(), normalize_table(), table_to_rows(), sections() (+12 more)

### Community 3 - "common.py"
Cohesion: 0.15
Nodes (8): Level, tool(), decorator(), Param, Cynogis Plugin Icon (icon.svg), Green Map Location Pin, is_optional(), _is_empty()

### Community 4 - "test_delineate_landcover_tool.py"
Cohesion: 0.08
Nodes (44): abort_test_process(), capturing_engine(), engine(), controlled_engine(), environment(), final_response(), done(), guard_free() (+36 more)

### Community 5 - "test_landcover_prepare.py"
Cohesion: 0.10
Nodes (35): _crs(), _DuckControl, _read(), _rectangle(), _rgbi(), _run(), sample(), test_already_cancelled_preparation_creates_no_output() (+27 more)

### Community 6 - "landcover_classify.py"
Cohesion: 0.08
Nodes (33): check_validity(), classify(), _code(), Condition, _expected(), load_rules(), _number(), _parse_radiometry() (+25 more)

### Community 7 - "Métriques paysagères"
Cohesion: 0.06
Nodes (34): circularity(), division_index(), dominance(), edge_density(), effective_mesh_size(), elongation(), fractal_dimension(), interpret_metrics() (+26 more)

### Community 8 - "Documentation projet"
Cohesion: 0.05
Nodes (49): Alignement de version (0.1.0, build_plugin --bump, test_version), Architecture deux processus (serveur MCP + plugin QGIS via pont TCP), Catalogue des outils (105 + 4 internes), Catalogue d'outils relayé et cache tools_cache.json, Compatibilité QGIS 3.38+ (Qt5) et 4.x (Qt6) via compat.py, Confidentialité : masquage des champs sensibles (privacy.py), Confirmation humaine DESTROY (register_detail_provider), ~/.cynogis/connection.json (découverte du pont) (+41 more)

### Community 9 - "shapefile.py"
Cohesion: 0.11
Nodes (16): truncate_field_names(), companion_paths(), export_plan(), sidecar_messages(), sidecar_report(), SidecarReport, size_messages(), test_truncate_field_names_sans_doublon() (+8 more)

### Community 10 - "test_persist_features.py"
Cohesion: 0.11
Nodes (16): _altered_reread(), _failing_replace(), _input_mutation(), _keep(), _load(), _rehash_segments(), _run(), _second_write() (+8 more)

### Community 11 - "test_landcover_segmentation_task.py"
Cohesion: 0.09
Nodes (42): _abort(), _aoi_wkb(), _blocking(), engine(), controlled_until_cancelled(), expect_busy(), guard_free(), isolated() (+34 more)

### Community 12 - "pathlib"
Cohesion: 0.10
Nodes (17): coarse_window(), compare_aoi_area(), ortho_fingerprint(), parse_acquisition_date(), validate_nir_band(), _aoi_geometry(), _aoi_mask(), _check() (+9 more)

### Community 14 - "Coefficients de surface"
Cohesion: 0.09
Nodes (25): CoefficientSpec, compute_all(), coverage_ratio(), density(), floor_area_ratio(), footprint_ratio(), interpret(), _key() (+17 more)

### Community 15 - "colors.py"
Cohesion: 0.12
Nodes (15): darken(), interpolate_ramp(), lighten(), mix(), parse_color(), to_hex(), to_rgba_string(), test_interpolate_ramp_extremites_conservees() (+7 more)

### Community 16 - "CynogisPlugin"
Cohesion: 0.09
Nodes (3): BridgeServer, classFactory(), CynogisPlugin

### Community 17 - "integration/test_landcover_simplify.py"
Cohesion: 0.08
Nodes (40): add_pays_code(), area(), by_class(), copy_real(), coverage_a(), coverage_from_wkt(), coverage_validate(), ellipsoidal() (+32 more)

### Community 18 - "get_vector_layer"
Cohesion: 0.08
Nodes (20): get_raster_layer(), _isopleths(), kernel_density_points(), buffer(), dissolve(), extract(), fix_geometries(), _name() (+12 more)

### Community 19 - "feature_request"
Cohesion: 0.09
Nodes (25): to_float(), convert_area(), convert_length(), feature_request(), iter_geometries(), _collect(), count_observations(), count_points_in_polygon() (+17 more)

### Community 20 - "JobManager"
Cohesion: 0.11
Nodes (6): Executor, Job, JobManager, test_jobmanager_double_finalization_error_fails_job(), test_cancel_all_continues_after_one_job_fails(), test_start_refuse_sur_un_gestionnaire_detache()

### Community 21 - "test_jobs.py"
Cohesion: 0.11
Nodes (45): LandcoverCancelledError, _audited(), make(), make_obia(), _req(), _segmentation_manager(), test_annulation(), test_annulation_obia_detachee_attend_le_callback_reel() (+37 more)

### Community 22 - "palettes.py"
Cohesion: 0.11
Nodes (12): distinct_colors(), validate_colors(), with_alpha(), landscape_palette(), register_palette(), resolve_colors(), validate_palette(), test_distinct_colors_sans_doublon() (+4 more)

### Community 23 - "core/proximity.py"
Cohesion: 0.14
Nodes (12): distance_matrix(), nearest(), _order_key(), ordered_ring(), setback_status(), test_distance_matrix_cases_absentes(), test_nearest_egalite_reproductible(), test_nearest_k_et_distance_max() (+4 more)

### Community 24 - "test_project_audit.py"
Cohesion: 0.16
Nodes (22): audit(), build_sections(), duplicate_name_findings(), _finding(), layer_findings(), add(), project_findings(), severity_counts() (+14 more)

### Community 25 - "Journal d'édition"
Cohesion: 0.10
Nodes (11): check_batch_size(), EditEntry, EditJournal, journal(), test_check_batch_size(), test_clear_cible(), test_count_for_operations(), test_describe_summary_lisible() (+3 more)

### Community 26 - "test_fielddata.py"
Cohesion: 0.13
Nodes (12): column_key(), parse_count(), parse_date(), parse_number(), read_csv(), standardize(), suggest_columns(), test_colonnes_kobo() (+4 more)

### Community 27 - "FakeExecutor"
Cohesion: 0.13
Nodes (9): FakeExecutor, _spy_manager(), generator(), test_apres_detachement_le_finisseur_n_est_plus_appele(), test_echec_de_fermeture_detache_reste_un_echec_technique(), generator(), test_lancement_refuse_par_l_executeur(), test_sans_detachement_le_finisseur_normal_est_appele() (+1 more)

### Community 28 - "compute_breaks"
Cohesion: 0.13
Nodes (20): clean_values(), compute_breaks(), _dedupe(), equal_interval(), natural_breaks(), pretty_breaks(), quantile_breaks(), standard_deviation_breaks() (+12 more)

### Community 29 - "test_bridge_lifecycle.py"
Cohesion: 0.13
Nodes (10): FakeDispatcher, FakeListener, FakeSocket, make_bridge(), request_line(), test_bridge_no_dispatch_after_stop_request(), test_bridge_socket_failure_does_not_block_others_and_is_retained(), test_bridge_stop_during_handle_line_drops_response_and_next_lines() (+2 more)

### Community 30 - "test_landcover_outputs_purge.py"
Cohesion: 0.11
Nodes (24): age(), deleted_names(), env(), junction(), outside(), refusals(), snapshot(), test_t1_confirmation_refusee_rien_supprime() (+16 more)

### Community 31 - "test_object_features.py"
Cohesion: 0.10
Nodes (35): _adjacency(), extract_object_features(), ObjectFeatures, _pixel_area(), assert_invariants(), assert_matches_oracle(), _FloatSubclass, _IntSubclass (+27 more)

### Community 32 - "core/landcover_simplify.py"
Cohesion: 0.06
Nodes (25): area_drift(), compare_units(), node_grid_rings(), _positive(), resolve_tolerance(), total_preserved(), _created(), _noded_copy() (+17 more)

### Community 33 - "core/taxref.py"
Cohesion: 0.13
Nodes (14): _columns(), find_file(), match_taxa(), name_key(), open_table(), read_statuses(), Statuses, Taxon (+6 more)

### Community 34 - "Résolution des recouvrements"
Cohesion: 0.10
Nodes (17): _comparable(), half_plane_corners(), needs_priority_field(), rank_records(), summarize_resolution(), _as_multipolygon(), _closer_parts(), records() (+9 more)

### Community 35 - "allocate"
Cohesion: 0.25
Nodes (6): allocate(), unit_id(), test_allocation_egale_et_strate_vide(), test_allocation_impossible(), test_allocation_proportionnelle(), test_unit_id()

### Community 36 - "LandcoverStepTask"
Cohesion: 0.11
Nodes (7): Fetch, LandcoverStepTask, _deferred(), _FetchTask, _Handle, ProcessingExecutor, forget()

### Community 37 - "Catalogue d'algorithmes"
Cohesion: 0.10
Nodes (14): AlgorithmSpec, get_spec(), is_allowed(), _matches(), search_algorithms(), normalize(), to_ascii(), test_liste_blanche() (+6 more)

### Community 38 - "test_landcover_task_finished.py"
Cohesion: 0.16
Nodes (17): isolated_guard(), make_task(), _obia_job(), tool(), patched(), Recorder, spin(), step() (+9 more)

### Community 39 - "core/landcover_quality.py"
Cohesion: 0.21
Nodes (8): confusion_metrics(), test_cas_limites(), test_desaccords_de_pontius(), test_group_of(), test_matrice_calculee_a_la_main(), test_pontius_cas_purs_et_vide(), test_pontius_somme_egale_au_desaccord(), test_reference_indeterminee_exclue_symetriquement()

### Community 40 - "geometry_kind"
Cohesion: 0.05
Nodes (49): Pacer, group_of(), get_class(), compute_coefficients(), _geometries(), landscape_metrics(), _load_zones(), _polygon_layer() (+41 more)

### Community 41 - "Historique des styles"
Cohesion: 0.16
Nodes (6): StyleHistory, StyleSnapshot, test_history_derniere_couche(), test_history_ignore_xml_vide(), test_history_profondeur_limitee(), test_history_push_pop()

### Community 42 - "persist.py"
Cohesion: 0.23
Nodes (6): _check_tables(), _directory(), persist_object_features(), _save_table(), _schema(), _snapshot()

### Community 43 - "HABREF"
Cohesion: 0.17
Nodes (10): correspond(), Habitat, _index(), load_correspondences(), load_typology(), match_habitats(), test_correspondances(), test_load_typology_filtre_la_typologie() (+2 more)

### Community 44 - "Tests de style"
Cohesion: 0.11
Nodes (22): build_categories(), _lookup(), normalize_geometry(), _number(), validate_labels(), validate_symbol(), test_build_categories_couleurs_automatiques(), test_build_categories_couleurs_imposees() (+14 more)

### Community 45 - "core/stakes.py"
Cohesion: 0.18
Nodes (12): Criterion, level_for(), level_number(), Override, parse_criteria(), parse_overrides(), parse_thresholds(), score() (+4 more)

### Community 46 - "get_vector_layer"
Cohesion: 0.07
Nodes (43): describe_summary(), FieldType, resolve_type(), begin_edit(), field_type_name(), geometry_from_wkt(), get_vector_layer(), is_shapefile() (+35 more)

### Community 47 - "Schéma des paramètres"
Cohesion: 0.21
Nodes (9): _check(), object_schema(), _type_ok(), validate_params(), test_defaults_applied(), test_integer_float_coerced(), test_invalid(), test_items_enum() (+1 more)

### Community 48 - "logging"
Cohesion: 0.24
Nodes (5): QgsLogHandler, setup_logging(), teardown_logging(), run(), main()

### Community 49 - "dataclasses"
Cohesion: 0.17
Nodes (16): _check(), _dataset(), _diagnostics(), _fingerprints(), _grid(), _load_inputs(), persist_segmentation(), _read_json() (+8 more)

### Community 50 - "fields.py"
Cohesion: 0.13
Nodes (16): coerce_record(), coerce_value(), _parse_date(), sanitize_field_name(), test_coerce_record_champ_inconnu_strict(), test_coerce_record_non_strict(), test_coerce_value(), test_coerce_value_date_invalide() (+8 more)

### Community 51 - "Tests zonage"
Cohesion: 0.18
Nodes (6): getfeature_url(), test_freshness(), test_getfeature_url_first_page_has_no_startindex(), test_getfeature_url_pagination_and_cql(), test_read_cache_meta_rejects_bad_files(), test_url_getfeature()

### Community 52 - "test_prepare_landcover_tool.py"
Cohesion: 0.14
Nodes (35): abort_test_process(), environment(), final_response(), done(), make_geotiff(), params(), patched(), _plain() (+27 more)

### Community 53 - "LandcoverControl"
Cohesion: 0.13
Nodes (12): landcover_control(), LandcoverControl, test_annulation_reconnue_par_les_jobs(), test_callback_failure_is_not_hidden(), test_cancellation_before_callback(), test_cancellation_check_failure_is_not_hidden(), test_cancellation_requested_during_callback(), progress() (+4 more)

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
Cohesion: 0.12
Nodes (9): AuditLog, Dispatcher, PermissionPolicy, spec_of(), ToolRegistry, ToolSpec, Env, env() (+1 more)

### Community 59 - "tasks.py"
Cohesion: 0.19
Nodes (3): _input_layers(), _needs_main_thread(), _take_layers()

### Community 60 - "run_cleanup_steps"
Cohesion: 0.12
Nodes (6): run_cleanup_steps(), test_cleanup_accepts_empty_sequence(), test_cleanup_collects_multiple_errors(), test_cleanup_continues_after_failure(), test_cleanup_does_not_swallow_process_interruptions(), test_cleanup_executes_every_step_in_order()

### Community 61 - "test_landcover_delineate.py"
Cohesion: 0.12
Nodes (25): _run_features(), _band(), _delineate(), _fields(), Recorder, test_caracteristiques_controle_de_type_incorrect(), test_double_echec_de_vectorisation_nettoie(), test_double_unite_morcelee_refusee() (+17 more)

### Community 62 - "test_landcover_merge.py"
Cohesion: 0.27
Nodes (10): _merge(), _tables(), test_arete_inconnue_refusee(), test_egalite_de_couleur_frontiere_la_plus_longue(), test_ilot_isole_conserve(), test_independance_de_l_ordre(), test_moyenne_ponderee_apres_fusion(), test_sans_fusion() (+2 more)

### Community 63 - "tools/zoning.py"
Cohesion: 0.08
Nodes (14): expression_context(), polygon_parts(), prepare_expression(), clip_reference_landcover(), _clipped(), _overlay(), fetch_wfs_layer(), _is_cancel() (+6 more)

### Community 64 - "contrast_ratio"
Cohesion: 0.22
Nodes (5): contrast_ratio(), readable_text_color(), relative_luminance(), test_contraste_extremes(), test_readable_text_color()

### Community 65 - "_finish_detached_job"
Cohesion: 0.22
Nodes (9): DetachedJobOutcome, _detail_text(), _finish_detached_job(), test_outcome_annulation_tardive_conserve_le_repertoire(), test_outcome_details_de_l_erreur_principale_prioritaires(), test_outcome_n_extrait_jamais_un_chemin_du_message(), test_outcome_rejette_les_chemins_non_textuels(), test_outcome_repli_sur_le_resultat() (+1 more)

### Community 66 - "test_landcover_sampling_tool.py"
Cohesion: 0.24
Nodes (11): run_now(), _map(), _plan(), project(), _rect(), _stratum_at(), test_estimate_from_annotated_points(), test_estimate_refuses_codes_outside_nomenclature() (+3 more)

### Community 67 - "describe"
Cohesion: 0.22
Nodes (6): describe(), describe_groups(), test_describe_basic(), test_describe_empty_and_single(), test_groups_sorted_by_sum(), test_to_float()

### Community 68 - "landcover_step_tasks.py"
Cohesion: 0.10
Nodes (11): _absolute_paths(), DelineateLandcover, ExtractLandcoverFeatures, SegmentLandcover, _run_delineation(), _run_preparation(), _run_segmentation(), test_annulation_specifique() (+3 more)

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
Cohesion: 0.17
Nodes (7): call_tool(), _cancel_and_observe(), _fetch_specs(), list_tools(), _progress_token(), _to_tool(), _wait_job()

### Community 73 - "test_job_lance_pendant_la_confirmation"
Cohesion: 0.10
Nodes (13): note(), boucle(), calcul(), effacer(), erreur_avant(), job_invalide(), lecture(), mesure_invalide() (+5 more)

### Community 74 - "Guide d'installation"
Cohesion: 0.22
Nodes (10): scripts/build_plugin.py --bump --repo, Variable CYNOGIS_REFERENTIALS_DIR, cynogis-server.exe, Guide d'installation Cynogis (poste entreprise), Branchement du client MCP (Claude Code, Claude Desktop, Codex), Partage réseau \\SERVEUR\Cynogis (plugins, serveur, referentials), Dépôt QGIS privé (plugins.xml), Tableau de dépannage (QGIS_UNAVAILABLE, BUSY, UNKNOWN…) (+2 more)

### Community 75 - "plugin_env"
Cohesion: 0.21
Nodes (19): critical(), fake_remove(), fake_write(), patched(), plugin_env(), pushes(), raises(), spin() (+11 more)

### Community 76 - "Règles métier réglementaires"
Cohesion: 0.22
Nodes (5): 2.1 Fichier de configuration des seuils, 2.3 Exclure Natura 2000, 2.4/2.5 Zonages Reunion et Mayotte, 2.6 Pre-diagnostic 100 % deterministe, Phase 2 : Robustesse reglementaire (pre-diagnostic)

### Community 77 - "core/landscape.py"
Cohesion: 0.08
Nodes (22): apply_mapping(), classes_for(), LandscapeClass, merge_nomenclature(), ndvi_deviation(), ndvi_range(), register(), score_match() (+14 more)

### Community 78 - "tools/project_audit.py"
Cohesion: 0.06
Nodes (36): looks_like_mojibake(), detect_territory(), Territory, clean_number(), crs_from_text(), crs_info(), enum_name(), extent_wgs84() (+28 more)

### Community 79 - "pytest"
Cohesion: 0.06
Nodes (42): aoi_window(), resampling_factor(), resolve_output_parent(), validate_rgb_bands(), test_decorator_checks(), _alias(), test_doctests_des_caracteristiques_d_objets(), root() (+34 more)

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

### Community 84 - "math"
Cohesion: 0.19
Nodes (8): estimate(), expected_accuracy(), load_config(), _ratio(), sample_size(), _sqrt(), _sum(), _variance_term()

### Community 85 - "math"
Cohesion: 0.09
Nodes (25): correlate(), correlation_pairs(), correlation_pvalue(), describe_categorical(), describe_full(), interpret_shape(), kurtosis(), linear_fit() (+17 more)

### Community 86 - "bbox_covers"
Cohesion: 0.50
Nodes (3): bbox_covers(), should_replace_cache(), test_bbox_rules()

### Community 87 - "test_landcover_trace.py"
Cohesion: 0.40
Nodes (3): test_acquisition_date_accepted(), test_acquisition_date_refused(), test_fingerprint_sha256_then_size_mtime_above_limit()

### Community 99 - "protocol.py"
Cohesion: 0.15
Nodes (11): new_token(), remove_connection_file(), write_connection_file(), decode_request(), _protocol_error(), remove_and_release_connection(), _line(), test_decode_invalid() (+3 more)

### Community 100 - "test_destroy_confirmation.py"
Cohesion: 0.10
Nodes (11): call(), FakeBox, Icon, StandardButton, FakeTimer, state(), test_couche_inconnue_refusee_avant_la_fenetre(), test_provider_en_erreur_quelconque_n_empeche_pas_la_confirmation() (+3 more)

### Community 101 - "Phase 1 : Fiabilite des calculs de surface"
Cohesion: 0.29
Nodes (7): 1.1 Tests de surfaces de reference (2975 / 4471), 1.2 Interdire les surfaces en EPSG:4326, 1.4 Surface projetee / surface 3D (MNT), 1.5 Gestion des doubles comptes, 1.6 Validation des geometries en entree, Phase 1 : Fiabilite des calculs de surface, Phase 6 : Donnees de reference locales (MNT, DEAL/PEIGEO, Borbonica)

### Community 102 - "check_surfaces.py"
Cohesion: 0.21
Nodes (5): check_site(), check_surface_3d(), square(), synthetic_dem(), utm_scale()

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
Cohesion: 0.18
Nodes (8): cache_matches(), cache_meta(), for_territory(), _inpn(), service_label(), Zoning, test_cache_meta_roundtrip_and_matching(), test_par_territoire()

### Community 108 - "apply_graduated_style"
Cohesion: 0.11
Nodes (17): _apply(), apply_categorized_style(), apply_graduated_style(), apply_landscape_style(), apply_single_style(), _categorized(), _distinct_values(), _kind() (+9 more)

### Community 109 - "Recorder"
Cohesion: 0.15
Nodes (6): Recorder, test_double_annulation_tardive_apres_99(), test_double_slic_annule_puis_echoue(), test_double_slic_demande_l_annulation(), test_real_annulation_a_99_supprime_le_temporaire(), test_real_controle_sequence_exacte()

### Community 110 - "BridgeServer"
Cohesion: 0.14
Nodes (5): Request, Response, finish(), collecting(), render_notes()

### Community 111 - "delineate.py"
Cohesion: 0.09
Nodes (14): unit_features(), DelineationConfig, library_versions(), traceability(), unit_provenance(), _validate_number(), _authority(), _load_features() (+6 more)

### Community 113 - "tools/landcover.py"
Cohesion: 0.12
Nodes (11): _build_preparation_step(), _build_segmentation_step(), _inspect_landcover_inputs(), _output_parent(), _read_aoi_geometry(), _reject(), _segmentation_directory(), add_to_group() (+3 more)

### Community 114 - "_status"
Cohesion: 0.23
Nodes (12): _detached(), _outcome(), finisher(), _status(), test_i1_comportement_historique_preserve(), test_i1_diagnostic_avec_statut_inattendu(), test_i1_echec_jamais_declasse_ni_code_inconnu_rejete(), test_i1_erreur_technique_apres_detachement() (+4 more)

### Community 115 - "_segmentation_manager"
Cohesion: 0.24
Nodes (9): _segment_step(), generator(), test_i1_reponse_finale_inconnue(), test_segment_detachee_ni_reprise_ni_audit(), segmentation_test(), test_segment_step_construction_valide_sans_lecture(), test_segment_step_exige_une_slicconfig_exacte(), test_segment_step_refuse_un_chemin_non_absolu() (+1 more)

### Community 117 - "core/terrain.py"
Cohesion: 0.09
Nodes (19): altitude_band(), aspect_sector(), degrees_to_percent(), distribution(), parse_bands(), percent_to_degrees(), reclass_table(), slope_class() (+11 more)

### Community 118 - "landcover_outputs.py"
Cohesion: 0.18
Nodes (12): children_first(), describe(), _is_link(), layers_inside(), OutputRun, _parents(), refusal(), _resolved() (+4 more)

### Community 119 - "test_detached_landcover_task.py"
Cohesion: 0.25
Nodes (15): guard_free(), isolated(), make_sample(), patched(), _req(), spin(), start_job(), stop_tasks() (+7 more)

### Community 120 - "Zoning"
Cohesion: 0.16
Nodes (8): cache_paths(), cache_root(), read_cache_meta(), _bbox_wgs84(), _cached_source(), _only_fields(), _write_cache(), test_cache_root_env_override()

### Community 121 - "_Sampler"
Cohesion: 0.21
Nodes (4): _cut(), _Sampler, _segment(), _systematic()

### Community 122 - "audit.py"
Cohesion: 0.31
Nodes (4): _truncate(), test_destroy_params_never_truncated(), test_long_params_truncated(), test_writes_jsonl_and_filters()

### Community 123 - "get_palette"
Cohesion: 0.22
Nodes (6): all_palettes(), get_palette(), load_user_palettes(), test_get_palette_etiree(), test_get_palette_inconnue(), test_load_user_palettes_ignore_les_erreurs()

### Community 124 - "ToolError"
Cohesion: 0.05
Nodes (47): ToolResult, ErrorCode, ToolError, unique_field_name(), clean_name(), unique_path(), export_atlas_pdf(), _from_template() (+39 more)

### Community 125 - "re"
Cohesion: 0.26
Nodes (6): build_zip(), bump_version(), main(), read_metadata(), write_repository(), write_version()

### Community 126 - "make_confirmer"
Cohesion: 0.25
Nodes (4): build_details(), make_confirmer(), confirm(), approve()

### Community 127 - "os"
Cohesion: 0.16
Nodes (23): scan_runs(), _chain(), _junction(), _make(), root(), _select(), test_age_and_ids_combine_with_and(), test_bad_older_than_days_is_refused() (+15 more)

### Community 128 - "sys"
Cohesion: 0.25
Nodes (11): check_python(), ensure_venv(), has_native_stubs(), install_stubs(), _is_link(), link_plugin(), load_env(), main() (+3 more)

### Community 130 - "Provenance"
Cohesion: 0.16
Nodes (10): age_days(), describe_sources(), freshness(), prescan_sections(), Provenance, provenance_from_data(), test_age_never_negative_and_tolerates_garbage(), test_describe_multiple_sources_and_missing() (+2 more)

### Community 131 - "_rewrite"
Cohesion: 0.18
Nodes (18): _analysis_outside_validity(), _implicit_mask(), _other_crs(), _read_bands(), _rewrite(), _rgb_mask_differs(), _rgb_without_photometric(), _set_pixel() (+10 more)

### Community 132 - "_prepare"
Cohesion: 0.17
Nodes (10): case(), islands(), _islands_mask(), _prepare(), sample(), _texture(), _chain(), _manifest() (+2 more)

### Community 133 - "hashlib"
Cohesion: 0.12
Nodes (8): merge_segments(), MergeResult, main(), rules_sha256(), unit_rows(), _fixture(), test_accord_surfacique_sur_le_calage(), test_fixture_correspond_aux_regles_livrees()

### Community 134 - "correlation_matrix"
Cohesion: 0.09
Nodes (12): is_sensitive_field(), mask_sensitive(), sensitive_fields(), check_geometries(), _error_kind(), geometry_report(), _geometry_repr(), get_features() (+4 more)

### Community 135 - "core/impacts.py"
Cohesion: 0.15
Nodes (10): build_table(), compare_variants(), direct_label(), ring_labels(), stake_weight(), n(), test_anneaux(), test_comparaison_variantes() (+2 more)

### Community 136 - "elevation_sample"
Cohesion: 0.18
Nodes (7): _clean(), elevation_sample(), _pixel_labels(), _read_window(), _sector_index(), _slope_aspect(), _surface_factors()

### Community 137 - "run_qgis_integration.py"
Cohesion: 0.22
Nodes (9): bootstrap(), build_bundle(), command(), _fail(), find_launcher(), isolated_env(), main(), probe() (+1 more)

### Community 138 - "test_landcover_persist.py"
Cohesion: 0.06
Nodes (44): _altered_reread(), _edit_manifest(), _failing_close(), _failing_replace(), _failing_write(), _keep(), _kernel(), _manifest() (+36 more)

### Community 140 - "list_style_options"
Cohesion: 0.29
Nodes (4): describe_palettes(), describe_options(), list_style_options(), test_describe_options_contenu()

### Community 141 - "PreparationConfig"
Cohesion: 0.29
Nodes (10): PrepareLandcover, PreparationConfig, _crs_wkt(), expect_busy_start(), make_obia_dispatcher(), obia(), tool(), obia_prepare_test() (+2 more)

### Community 142 - "format_number"
Cohesion: 0.33
Nodes (4): format_number(), range_labels(), test_format_number_francais(), test_range_labels()

### Community 143 - "landcover_cleanup.py"
Cohesion: 0.10
Nodes (16): usable_root(), _delete_run(), _layer_sources(), list_landcover_outputs(), _mb(), _purge_details(), purge_landcover_outputs(), _release_ogr() (+8 more)

### Community 144 - "execute_pyqgis"
Cohesion: 0.09
Nodes (11): blocking_calls(), risky_names(), _as_generator(), _details(), execute_pyqgis(), _failure(), _fetch(), _run_algorithm() (+3 more)

### Community 146 - "assess"
Cohesion: 0.40
Nodes (3): assess(), zoning_state(), test_pre_diagnostic()

### Community 148 - "RecordingJobs"
Cohesion: 0.33
Nodes (3): RecordingJobs, test_plugin_project_signals_cancel_without_detaching(), test_plugin_unload_detaches_finishers_before_cancelling()

### Community 149 - "re"
Cohesion: 0.21
Nodes (3): foreign_pyqgis_reason(), skip_if_foreign_pyqgis(), test_versions_aligned()

### Community 150 - "run_algorithm"
Cohesion: 0.22
Nodes (4): _allowed(), describe_algorithm(), list_algorithms(), run_algorithm()

### Community 156 - "delineate_landcover"
Cohesion: 0.32
Nodes (3): delineate_landcover(), _ellipsoidal_total(), prepare_landcover_inputs()

### Community 157 - "Pause"
Cohesion: 0.33
Nodes (5): Pause, test_pacer_ne_cede_qu_apres_l_intervalle(), test_run_now(), algo(), steps()

## Knowledge Gaps
- **40 isolated node(s):** `cynogis-server`, `metadata.txt (Cynogis Reunion-Mayotte 0.1.0)`, `1.2 Interdire les surfaces en EPSG:4326`, `1.5 Gestion des doubles comptes`, `1.6 Validation des geometries en entree` (+35 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1202 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **29 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ToolError` connect `ToolError` to `tools/webservices.py`, `common.py`, `test_delineate_landcover_tool.py`, `correlation_matrix`, `elevation_sample`, `test_landcover_segmentation_task.py`, `PreparationConfig`, `landcover_cleanup.py`, `CynogisPlugin`, `execute_pyqgis`, `get_vector_layer`, `feature_request`, `JobManager`, `test_jobs.py`, `run_algorithm`, `FakeExecutor`, `delineate_landcover`, `core/landcover_simplify.py`, `LandcoverStepTask`, `test_landcover_task_finished.py`, `geometry_kind`, `get_vector_layer`, `Schéma des paramètres`, `test_prepare_landcover_tool.py`, `test_landcover_guard.py`, `test_evaluate_landcover_tool.py`, `Dispatcher`, `tasks.py`, `run_cleanup_steps`, `tools/zoning.py`, `_finish_detached_job`, `test_landcover_sampling_tool.py`, `landcover_step_tasks.py`, `test_dispatcher.py`, `test_job_lance_pendant_la_confirmation`, `plugin_env`, `tools/project_audit.py`, `find_source_file`, `protocol.py`, `test_destroy_confirmation.py`, `apply_graduated_style`, `BridgeServer`, `tools/landcover.py`, `_status`, `_segmentation_manager`, `make_confirmer`?**
  _High betweenness centrality (0.092) - this node is a cross-community bridge._
- **Are the 127 inferred relationships involving `ToolError` (e.g. with `Response` and `BridgeServer`) actually correct?**
  _`ToolError` has 127 INFERRED edges - model-reasoned connections that need verification._
- **What connects `cynogis-server`, `metadata.txt (Cynogis Reunion-Mayotte 0.1.0)`, `1.2 Interdire les surfaces en EPSG:4326` to the rest of the system?**
  _40 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `BridgeError` be split into smaller, more focused modules?**
  _Cohesion score 0.14153846153846153 - nodes in this community are weakly interconnected._
- **Why does `ErrorCode` connect `ToolError` to `tools/webservices.py`, `common.py`, `test_delineate_landcover_tool.py`, `correlation_matrix`, `elevation_sample`, `test_landcover_segmentation_task.py`, `PreparationConfig`, `landcover_cleanup.py`, `CynogisPlugin`, `execute_pyqgis`, `get_vector_layer`, `feature_request`, `JobManager`, `test_jobs.py`, `run_algorithm`, `FakeExecutor`, `delineate_landcover`, `core/landcover_simplify.py`, `LandcoverStepTask`, `test_landcover_task_finished.py`, `geometry_kind`, `get_vector_layer`, `Schéma des paramètres`, `test_prepare_landcover_tool.py`, `test_landcover_guard.py`, `Dispatcher`, `tasks.py`, `run_cleanup_steps`, `tools/zoning.py`, `_finish_detached_job`, `test_landcover_sampling_tool.py`, `landcover_step_tasks.py`, `test_dispatcher.py`, `test_job_lance_pendant_la_confirmation`, `plugin_env`, `tools/project_audit.py`, `find_source_file`, `protocol.py`, `test_destroy_confirmation.py`, `apply_graduated_style`, `tools/landcover.py`, `_status`, `_segmentation_manager`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._
- **Are the 189 inferred relationships involving `ErrorCode` (e.g. with `decode_request()` and `_protocol_error()`) actually correct?**
  _`ErrorCode` has 189 INFERRED edges - model-reasoned connections that need verification._
- **Should `tools/webservices.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05630834086118639 - nodes in this community are weakly interconnected._