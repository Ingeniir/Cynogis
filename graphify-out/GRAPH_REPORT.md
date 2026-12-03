# Graph Report - cynogis  (2026-11-27)

## Corpus Check
- 177 files · ~149,434 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 3)

## Summary
- 3259 nodes · 9624 edges · 143 communities (116 shown, 27 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 997 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `90237d0f`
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
- list_coefficients
- test_persist_features.py
- test_landcover_segmentation_task.py
- prepare.py
- shapefile.py
- Coefficients de surface
- colors.py
- CynogisPlugin
- core/referentials.py
- numpy
- feature_request
- JobManager
- test_jobs.py
- collections_abc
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
- test_job_lance_pendant_la_confirmation
- qgis_pyqt_qtcore
- _finish_detached_job
- SegmentLandcover
- run_qgis_integration.py
- jobs.py
- test_detached_landcover_task.py
- fields.py
- test_connection.py
- app.py
- CatalogClient
- Guide d'installation
- PreparationConfig
- Règles métier réglementaires
- normalize
- layers.py
- pytest
- find_source_file
- Règles d'architecture
- ._start_bridge
- Adding a tool (@tool decorator, Param, docstring)
- tools/project_audit.py
- math
- _sources
- territory.py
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
- fetch_wfs_layer
- styling.py
- clean_name
- tools/proximity.py
- core/project_audit.py
- Iface
- prepare_expression
- _status
- _segmentation_manager
- BridgeServer
- core/atlas.py
- open_table
- require_field
- Zoning
- format_number
- run_to_project
- _rewrite
- BridgeServer
- contrast_ratio
- pyqgis.py
- get_palette
- FakeBridgeServer
- Provenance
- _build_preparation_step
- describe_groups
- add_to_group
- Executor
- Env
- policy.py
- _closer_parts
- test_landcover_persist.py
- RecordingJobs
- ScriptedClient
- RefusingTaskManager
- truncate_field_names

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
- `test_describe_empty_and_single()` --calls--> `describe()`  [INFERRED]
  tests/unit/test_stats.py → plugin/cynogis/core/stats.py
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

## Communities (143 total, 27 thin omitted)

### Community 0 - "BridgeError"
Cohesion: 0.16
Nodes (18): BridgeError, BridgeResult, FakeClient, test_wait_job_annule_dans_qgis(), scenario(), test_wait_job_delai_depasse(), test_wait_job_interroge_jusqu_au_resultat(), install_client() (+10 more)

### Community 1 - "tools/webservices.py"
Cohesion: 0.07
Nodes (42): is_natura2000_layer(), capabilities_url(), catalog(), check_url(), _child_text(), _children_text(), choose_crs(), _crs_list() (+34 more)

### Community 2 - "report.py"
Cohesion: 0.10
Nodes (20): build_html(), build_markdown(), _escape_cell(), _image_src(), normalize_sections(), normalize_table(), table_to_rows(), sections() (+12 more)

### Community 3 - "common.py"
Cohesion: 0.11
Nodes (13): unique_field_name(), Level, tool(), decorator(), Param, Cynogis Plugin Icon (icon.svg), Green Map Location Pin, _allowed() (+5 more)

### Community 4 - "test_segment_landcover_tool.py"
Cohesion: 0.05
Nodes (53): foreign_pyqgis_reason(), skip_if_foreign_pyqgis(), _run(), _segmentation(), test_prevalidation_sans_tache(), test_real_chaine_complete_jusqu_a_la_couche(), test_task_annulation_des_caracteristiques(), isolated_guard() (+45 more)

### Community 5 - "test_landcover_prepare.py"
Cohesion: 0.12
Nodes (26): _crs(), _DerivedControl, _read(), _rectangle(), _run(), sample(), test_already_cancelled_preparation_creates_no_output(), test_cancellation_cleans_own_outputs() (+18 more)

### Community 6 - "shapefiles.py"
Cohesion: 0.16
Nodes (10): looks_like_mojibake(), crs_from_text(), output_dir(), check_shapefile(), export_layer(), load_layer(), _mojibake_hint(), _scan_sidecars() (+2 more)

### Community 7 - "Métriques paysagères"
Cohesion: 0.06
Nodes (34): circularity(), division_index(), dominance(), edge_density(), effective_mesh_size(), elongation(), fractal_dimension(), largest_patch_index() (+26 more)

### Community 8 - "Documentation projet"
Cohesion: 0.05
Nodes (49): Alignement de version (0.1.0, build_plugin --bump, test_version), Architecture deux processus (serveur MCP + plugin QGIS via pont TCP), Catalogue des outils (105 + 4 internes), Catalogue d'outils relayé et cache tools_cache.json, Compatibilité QGIS 3.38+ (Qt5) et 4.x (Qt6) via compat.py, Confidentialité : masquage des champs sensibles (privacy.py), Confirmation humaine DESTROY (register_detail_provider), ~/.cynogis/connection.json (découverte du pont) (+41 more)

### Community 10 - "test_persist_features.py"
Cohesion: 0.08
Nodes (26): case(), _full_aoi(), islands(), _islands_mask(), _prepare(), sample(), _texture(), _altered_reread() (+18 more)

### Community 11 - "test_landcover_segmentation_task.py"
Cohesion: 0.10
Nodes (40): _abort(), _aoi_wkb(), _blocking(), controlled_until_cancelled(), expect_busy(), guard_free(), isolated(), make_dispatcher() (+32 more)

### Community 12 - "prepare.py"
Cohesion: 0.19
Nodes (11): aoi_window(), _aoi_geometry(), _aoi_mask(), _check(), _dataset(), _json_number(), prepare_native_inputs(), _read_source() (+3 more)

### Community 13 - "shapefile.py"
Cohesion: 0.12
Nodes (14): companion_paths(), export_plan(), sidecar_messages(), sidecar_report(), SidecarReport, size_messages(), test_export_plan_renommage(), test_export_plan_type_non_supporte() (+6 more)

### Community 14 - "Coefficients de surface"
Cohesion: 0.09
Nodes (25): CoefficientSpec, compute_all(), coverage_ratio(), density(), floor_area_ratio(), footprint_ratio(), interpret(), _key() (+17 more)

### Community 15 - "colors.py"
Cohesion: 0.11
Nodes (16): darken(), interpolate_ramp(), lighten(), mix(), parse_color(), to_hex(), to_rgba_string(), with_alpha() (+8 more)

### Community 17 - "core/referentials.py"
Cohesion: 0.09
Nodes (24): _covers(), find_source_file(), is_agricultural(), map_cirad(), map_feature(), map_ocsge(), Rule, _segments() (+16 more)

### Community 18 - "numpy"
Cohesion: 0.12
Nodes (9): _clean(), elevation_sample(), _pixel_labels(), _read_window(), _sector_index(), _slope_aspect(), _surface_factors(), check_surface_3d() (+1 more)

### Community 19 - "feature_request"
Cohesion: 0.05
Nodes (53): Pacer, interpret_metrics(), needs_priority_field(), compute_coefficients(), _geometries(), landscape_metrics(), _load_zones(), _polygon_layer() (+45 more)

### Community 20 - "JobManager"
Cohesion: 0.15
Nodes (4): Job, JobManager, test_jobmanager_double_finalization_error_fails_job(), test_cancel_all_continues_after_one_job_fails()

### Community 21 - "test_jobs.py"
Cohesion: 0.12
Nodes (42): PreparationCancelledError, _audited(), make(), make_obia(), _req(), test_annulation(), test_annulation_obia_detachee_attend_le_callback_reel(), test_annulation_pendant_une_pause() (+34 more)

### Community 22 - "collections_abc"
Cohesion: 0.09
Nodes (15): distinct_colors(), validate_colors(), describe_palettes(), landscape_palette(), load_user_palettes(), register_palette(), resolve_colors(), validate_palette() (+7 more)

### Community 23 - "json"
Cohesion: 0.19
Nodes (8): decode_request(), _protocol_error(), Request, _line(), test_decode_invalid(), test_decode_valid(), test_missing_token_is_unauthorized(), test_response_encode_has_audit_id()

### Community 24 - "test_project_audit.py"
Cohesion: 0.25
Nodes (15): audit(), layer_findings(), project_findings(), severities(), test_audit_trie_par_gravite_et_detecte_doublons(), test_carte_d_ensemble_inseree_apres_le_projet(), test_couche_invalide_critique_et_seule(), test_couche_memoire_modifiee_et_raster_sans_nodata() (+7 more)

### Community 25 - "Journal d'édition"
Cohesion: 0.10
Nodes (11): check_batch_size(), EditEntry, EditJournal, journal(), test_check_batch_size(), test_clear_cible(), test_count_for_operations(), test_describe_summary_lisible() (+3 more)

### Community 26 - "test_dispatcher.py"
Cohesion: 0.24
Nodes (13): crash(), double(), make(), metier(), _req(), supprimer(), test_decorator_checks(), test_destroy_with_confirmation() (+5 more)

### Community 27 - "FakeExecutor"
Cohesion: 0.15
Nodes (7): note(), FakeExecutor, job_invalide(), mesure_invalide(), test_echec_de_fermeture_detache_reste_un_echec_technique(), generator(), test_notes_ajoutees_aux_warnings()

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
Cohesion: 0.14
Nodes (17): build_zip(), bump_version(), main(), read_metadata(), write_repository(), write_version(), check_python(), ensure_venv() (+9 more)

### Community 33 - "core/fielddata.py"
Cohesion: 0.13
Nodes (12): column_key(), parse_count(), parse_date(), parse_number(), read_csv(), standardize(), suggest_columns(), test_colonnes_kobo() (+4 more)

### Community 34 - "Résolution des recouvrements"
Cohesion: 0.16
Nodes (14): _comparable(), half_plane_corners(), rank_records(), summarize_resolution(), records(), test_egalite_stable(), test_half_plane_centres_confondus(), test_half_plane_contient_le_milieu_cote_a() (+6 more)

### Community 35 - "allocate"
Cohesion: 0.25
Nodes (6): allocate(), unit_id(), test_allocation_egale_et_strate_vide(), test_allocation_impossible(), test_allocation_proportionnelle(), test_unit_id()

### Community 36 - "ProcessingExecutor"
Cohesion: 0.09
Nodes (9): Fetch, LandcoverPreparationTask, _FetchTask, _Handle, _input_layers(), _needs_main_thread(), ProcessingExecutor, forget() (+1 more)

### Community 37 - "Catalogue d'algorithmes"
Cohesion: 0.13
Nodes (11): AlgorithmSpec, get_spec(), is_allowed(), _matches(), search_algorithms(), normalize(), list_algorithms(), test_liste_blanche() (+3 more)

### Community 38 - "FakeSocket"
Cohesion: 0.14
Nodes (9): FakeDispatcher, FakeListener, FakeSocket, make_bridge(), request_line(), test_bridge_no_dispatch_after_stop_request(), test_bridge_socket_failure_does_not_block_others_and_is_retained(), test_bridge_stop_during_handle_line_drops_response_and_next_lines() (+1 more)

### Community 39 - "Distances"
Cohesion: 0.14
Nodes (12): distance_matrix(), nearest(), _order_key(), ordered_ring(), setback_status(), test_distance_matrix_cases_absentes(), test_nearest_egalite_reproductible(), test_nearest_k_et_distance_max() (+4 more)

### Community 40 - "persist.py"
Cohesion: 0.19
Nodes (14): _check(), _dataset(), _diagnostics(), _fingerprints(), _grid(), _load_inputs(), persist_segmentation(), _read_json() (+6 more)

### Community 41 - "Historique des styles"
Cohesion: 0.16
Nodes (6): StyleHistory, StyleSnapshot, test_history_derniere_couche(), test_history_ignore_xml_vide(), test_history_profondeur_limitee(), test_history_push_pop()

### Community 42 - "delineate.py"
Cohesion: 0.14
Nodes (15): DelineationControl, _load_features(), persist_delineation(), _snapshot(), _write_units(), _check_tables(), _directory(), persist_object_features() (+7 more)

### Community 43 - "HABREF"
Cohesion: 0.17
Nodes (10): correspond(), Habitat, _index(), load_correspondences(), load_typology(), match_habitats(), test_correspondances(), test_load_typology_filtre_la_typologie() (+2 more)

### Community 44 - "Tests de style"
Cohesion: 0.11
Nodes (22): build_categories(), _lookup(), normalize_geometry(), _number(), validate_labels(), validate_symbol(), test_build_categories_couleurs_automatiques(), test_build_categories_couleurs_imposees() (+14 more)

### Community 45 - "core/stakes.py"
Cohesion: 0.09
Nodes (21): build_table(), compare_variants(), direct_label(), ring_labels(), stake_weight(), Criterion, level_for(), level_number() (+13 more)

### Community 46 - "core/zoning.py"
Cohesion: 0.14
Nodes (11): assess(), bbox_covers(), cache_matches(), cache_meta(), _inpn(), should_replace_cache(), Zoning, zoning_state() (+3 more)

### Community 47 - "Schéma des paramètres"
Cohesion: 0.19
Nodes (9): _check(), object_schema(), _type_ok(), validate_params(), test_defaults_applied(), test_integer_float_coerced(), test_invalid(), test_items_enum() (+1 more)

### Community 48 - "logging"
Cohesion: 0.33
Nodes (3): QgsLogHandler, setup_logging(), teardown_logging()

### Community 49 - "core/taxref.py"
Cohesion: 0.17
Nodes (11): _columns(), match_taxa(), name_key(), read_statuses(), Statuses, Taxon, listed(), _values() (+3 more)

### Community 50 - "test_fields.py"
Cohesion: 0.14
Nodes (15): coerce_record(), coerce_value(), _parse_date(), resolve_type(), test_coerce_record_champ_inconnu_strict(), test_coerce_record_non_strict(), test_coerce_value(), test_coerce_value_date_invalide() (+7 more)

### Community 51 - "Tests zonage"
Cohesion: 0.14
Nodes (8): getfeature_url(), status(), test_freshness(), test_getfeature_url_first_page_has_no_startindex(), test_getfeature_url_pagination_and_cql(), test_read_cache_meta_rejects_bad_files(), test_statut(), test_url_getfeature()

### Community 52 - "test_prepare_landcover_tool.py"
Cohesion: 0.16
Nodes (29): abort_test_process(), environment(), final_response(), done(), make_geotiff(), params(), patched(), _plain() (+21 more)

### Community 53 - "PreparationControl"
Cohesion: 0.09
Nodes (19): PreparationControl, SegmentationCancelledError, SegmentationControl, LandcoverSegmentationTask, test_double_annulation_initiale_sans_lecture(), test_callback_failure_is_not_hidden(), test_cancellation_before_callback(), test_cancellation_check_failure_is_not_hidden() (+11 more)

### Community 54 - "Feuille de route"
Cohesion: 0.13
Nodes (13): Feuille de route Cynogis, Jalons, Phase 0 : Outillage du developpement, Phase 4 : Specificites de Mayotte (Chido, Fani Maore, cadastre), Phase 5 : Modules metier (EEE, ERC, FRAGSTATS, habitats), Phase 0 : Outillage du développement (prérequis), Phase 1 : Fiabilité des calculs de surface (priorité critique), Phase 2 : Robustesse réglementaire (pré-diagnostic) (+5 more)

### Community 55 - "test_landcover_guard.py"
Cohesion: 0.17
Nodes (15): expect_busy(), in_thread(), is_free(), isolated_property(), patched(), test_executor_addtask_refusal_releases_guard(), test_executor_constructor_failure_releases_guard(), test_executor_instances_share_the_guard() (+7 more)

### Community 56 - "ErrorCode"
Cohesion: 0.08
Nodes (40): ToolResult, describe_summary(), ToolError, begin_edit(), geometry_from_wkt(), get_vector_layer(), is_shapefile(), layer_field_types() (+32 more)

### Community 57 - "test_landcover_segment.py"
Cohesion: 0.09
Nodes (37): _masked_gaussian(), _positive_float(), segment_rgb(), SlicConfig, assert_contract(), forbidden_slic(), irregular_mask_with_hole(), raises() (+29 more)

### Community 58 - "ToolRegistry"
Cohesion: 0.15
Nodes (3): PermissionPolicy, ToolRegistry, Env

### Community 59 - "ToolError"
Cohesion: 0.07
Nodes (16): ErrorCode, export_table(), _project_target(), save_project(), _save_project_details(), _write_csv(), write_document(), write_pdf() (+8 more)

### Community 60 - "run_cleanup_steps"
Cohesion: 0.13
Nodes (6): run_cleanup_steps(), test_cleanup_accepts_empty_sequence(), test_cleanup_collects_multiple_errors(), test_cleanup_continues_after_failure(), test_cleanup_does_not_swallow_process_interruptions(), test_cleanup_executes_every_step_in_order()

### Community 61 - "test_landcover_delineate.py"
Cohesion: 0.10
Nodes (19): DelineationCancelledError, FeatureExtractionCancelledError, FeatureExtractionControl, _band(), _delineate(), Recorder, test_double_echec_de_vectorisation_nettoie(), test_double_unite_morcelee_refusee() (+11 more)

### Community 62 - "test_landcover_merge.py"
Cohesion: 0.09
Nodes (15): merge_segments(), MergeResult, _Sampler, _segment(), _systematic(), _merge(), _tables(), test_arete_inconnue_refusee() (+7 more)

### Community 63 - "test_job_lance_pendant_la_confirmation"
Cohesion: 0.12
Nodes (9): boucle(), calcul(), effacer(), erreur_avant(), lecture(), sans_etape(), telechargement(), test_job_lance_pendant_la_confirmation() (+1 more)

### Community 64 - "qgis_pyqt_qtcore"
Cohesion: 0.32
Nodes (3): acquire_landcover_guard(), release(), _application()

### Community 65 - "_finish_detached_job"
Cohesion: 0.22
Nodes (9): DetachedJobOutcome, _detail_text(), _finish_detached_job(), test_outcome_annulation_tardive_conserve_le_repertoire(), test_outcome_details_de_l_erreur_principale_prioritaires(), test_outcome_n_extrait_jamais_un_chemin_du_message(), test_outcome_rejette_les_chemins_non_textuels(), test_outcome_repli_sur_le_resultat() (+1 more)

### Community 66 - "SegmentLandcover"
Cohesion: 0.11
Nodes (11): SegmentLandcover, _build_segmentation_step(), _checked_parent(), delineate_landcover(), _ellipsoidal_total(), extract_landcover_features(), _output_parent(), prepare_landcover_inputs() (+3 more)

### Community 67 - "run_qgis_integration.py"
Cohesion: 0.22
Nodes (9): bootstrap(), build_bundle(), command(), _fail(), find_launcher(), isolated_env(), main(), probe() (+1 more)

### Community 68 - "jobs.py"
Cohesion: 0.09
Nodes (10): _absolute_paths(), DelineateLandcover, ExtractLandcoverFeatures, DelineationConfig, _validate_number(), LandcoverStepTask, test_annulation_specifique(), test_config_bornes_acceptees() (+2 more)

### Community 69 - "test_detached_landcover_task.py"
Cohesion: 0.22
Nodes (17): _crs_wkt(), expect_busy_start(), guard_free(), isolated(), make_sample(), patched(), _req(), spin() (+9 more)

### Community 70 - "fields.py"
Cohesion: 0.16
Nodes (5): FieldType, sanitize_field_name(), to_ascii(), test_sanitize_reserve(), test_versions_aligned()

### Community 71 - "test_connection.py"
Cohesion: 0.18
Nodes (11): conn_file(), _deny_unlink(), test_invalid_json_ignored_by_default(), test_invalid_json_raises_in_strict_mode(), test_missing_file_is_accepted(), test_other_instance_file_is_kept(), test_permission_error_on_delete_is_silent_by_default(), test_permission_error_on_delete_raises_in_strict_mode() (+3 more)

### Community 72 - "app.py"
Cohesion: 0.15
Nodes (9): call_tool(), _cancel_and_observe(), _fetch_specs(), list_tools(), _progress_token(), run(), _to_tool(), _wait_job() (+1 more)

### Community 74 - "Guide d'installation"
Cohesion: 0.22
Nodes (10): scripts/build_plugin.py --bump --repo, Variable CYNOGIS_REFERENTIALS_DIR, cynogis-server.exe, Guide d'installation Cynogis (poste entreprise), Branchement du client MCP (Claude Code, Claude Desktop, Codex), Partage réseau \\SERVEUR\Cynogis (plugins, serveur, referentials), Dépôt QGIS privé (plugins.xml), Tableau de dépannage (QGIS_UNAVAILABLE, BUSY, UNKNOWN…) (+2 more)

### Community 75 - "PreparationConfig"
Cohesion: 0.20
Nodes (9): PrepareLandcover, PreparationConfig, make_obia_dispatcher(), obia(), tool(), step(), obia_prepare_test(), test_preparation_default_limit() (+1 more)

### Community 76 - "Règles métier réglementaires"
Cohesion: 0.22
Nodes (5): 2.1 Fichier de configuration des seuils, 2.3 Exclure Natura 2000, 2.4/2.5 Zonages Reunion et Mayotte, 2.6 Pre-diagnostic 100 % deterministe, Phase 2 : Robustesse reglementaire (pre-diagnostic)

### Community 77 - "normalize"
Cohesion: 0.07
Nodes (24): apply_mapping(), classes_for(), get_class(), LandscapeClass, merge_nomenclature(), ndvi_deviation(), ndvi_range(), register() (+16 more)

### Community 78 - "layers.py"
Cohesion: 0.11
Nodes (16): clean_number(), crs_info(), enum_name(), get_layer(), territory_info(), inspect_landcover_inputs(), get_layer_info(), get_raster_info() (+8 more)

### Community 79 - "pytest"
Cohesion: 0.09
Nodes (36): LandcoverConfig, resolve_output_parent(), validate_rgb_bands(), _alias(), root(), test_aoi_window(), test_aoi_window_outside_raster(), test_config_is_immutable() (+28 more)

### Community 80 - "find_source_file"
Cohesion: 0.15
Nodes (5): referentials_directory(), sources_for(), list_reference_sources(), _open(), test_sources_for_territoire()

### Community 81 - "Règles d'architecture"
Cohesion: 0.33
Nodes (4): Bridge protocol v1 (JSON-lines + token), ~/.cynogis/connection.json discovery file, Cynogis (CLAUDE.md working rules), ~/.cynogis/tools_cache.json catalogue cache

### Community 82 - "._start_bridge"
Cohesion: 0.14
Nodes (6): new_token(), remove_connection_file(), write_connection_file(), remove_and_release_connection(), spin(), test_real_socket_cycle_on_ephemeral_port()

### Community 83 - "Adding a tool (@tool decorator, Param, docstring)"
Cohesion: 0.40
Nodes (4): Adding a tool (@tool decorator, Param, docstring), Edit buffer + core/edits.py JOURNAL, core/jobs.py::note warnings from shared helpers, Territory CRS: Reunion EPSG:2975, Mayotte EPSG:4471

### Community 84 - "tools/project_audit.py"
Cohesion: 0.10
Nodes (15): extent_wgs84(), file_format(), layer_kind(), rect_to_list(), source_path(), _error_kind(), geometry_report(), _geometry_repr() (+7 more)

### Community 85 - "math"
Cohesion: 0.09
Nodes (16): describe_categorical(), describe_full(), interpret_shape(), kurtosis(), percentile(), ranks(), skewness(), _t95() (+8 more)

### Community 86 - "_sources"
Cohesion: 0.17
Nodes (7): service_label(), _bbox_wgs84(), _cached_source(), _local_source(), _only_fields(), Source, _sources()

### Community 87 - "territory.py"
Cohesion: 0.17
Nodes (7): detect_territory(), mentions_natura2000(), Territory, test_detect(), test_is_natura2000_layer(), test_mentions_natura2000(), test_natura2000_absent_du_code()

### Community 89 - "AlgCall"
Cohesion: 0.14
Nodes (14): AlgCall, Pause, run_now(), _spy_manager(), generator(), test_apres_detachement_le_finisseur_n_est_plus_appele(), test_pacer_ne_cede_qu_apres_l_intervalle(), test_run_now() (+6 more)

### Community 101 - "Phase 1 : Fiabilite des calculs de surface"
Cohesion: 0.29
Nodes (7): 1.1 Tests de surfaces de reference (2975 / 4471), 1.2 Interdire les surfaces en EPSG:4326, 1.4 Surface projetee / surface 3D (MNT), 1.5 Gestion des doubles comptes, 1.6 Validation des geometries en entree, Phase 1 : Fiabilite des calculs de surface, Phase 6 : Donnees de reference locales (MNT, DEAL/PEIGEO, Borbonica)

### Community 102 - "test_terrain.py"
Cohesion: 0.09
Nodes (19): altitude_band(), aspect_sector(), degrees_to_percent(), distribution(), parse_bands(), percent_to_degrees(), reclass_table(), slope_class() (+11 more)

### Community 103 - "Security rules (no bypass, no overwrite, no sensitive species/cadastral data)"
Cohesion: 0.33
Nodes (4): Job response and polling (get_job_status / cancel_job), Permission levels READ / CREATE / MODIFY / DESTROY, run_to_project / save_to_project output pipeline, 3.4 Audit des garde-fous

### Community 104 - "Phase 3 : Tracabilite et confidentialite"
Cohesion: 0.50
Nodes (4): 1.3 Methode plane ou ellipsoidale documentee, 3.1 Encart de tracabilite automatique, 3.2/3.3 Donnees sensibles et filtrage RGPD, Phase 3 : Tracabilite et confidentialite

### Community 105 - "BridgeError"
Cohesion: 0.23
Nodes (4): main(), QgisBridgeClient, test_client_reponse_illisible(), scenario()

### Community 107 - "fetch_wfs_layer"
Cohesion: 0.18
Nodes (6): for_territory(), fetch_wfs_layer(), _is_cancel(), regulatory_prescan(), _wfs_features(), test_par_territoire()

### Community 108 - "styling.py"
Cohesion: 0.11
Nodes (20): _apply(), apply_categorized_style(), apply_graduated_style(), apply_landscape_style(), apply_single_style(), _categorized(), _distinct_values(), get_layer_style() (+12 more)

### Community 109 - "clean_name"
Cohesion: 0.18
Nodes (7): clean_name(), unique_path(), _output_path(), save_style_file(), test_clean_name(), test_normalize(), test_unique_path_never_overwrites()

### Community 110 - "tools/proximity.py"
Cohesion: 0.07
Nodes (24): describe(), describe_groups(), convert_area(), convert_length(), dissolved_areas(), length_m(), overlap_warning(), perimeter_m() (+16 more)

### Community 111 - "core/project_audit.py"
Cohesion: 0.23
Nodes (8): build_sections(), duplicate_name_findings(), _finding(), add(), severity_counts(), verdict(), _yes_no(), audit_project()

### Community 113 - "prepare_expression"
Cohesion: 0.17
Nodes (5): expression_context(), prepare_expression(), _isopleths(), kernel_density_points(), _style()

### Community 114 - "_status"
Cohesion: 0.26
Nodes (11): _detached(), _outcome(), finisher(), _status(), test_i1_diagnostic_avec_statut_inattendu(), test_i1_echec_jamais_declasse_ni_code_inconnu_rejete(), test_i1_erreur_technique_apres_detachement(), test_i1_interrogations_repetees_stables() (+3 more)

### Community 115 - "_segmentation_manager"
Cohesion: 0.16
Nodes (14): _segment_step(), _segmentation_manager(), generator(), test_segment_annulation_attend_le_callback_et_reste_idempotente(), test_segment_annulation_depuis_qgis_sans_demande(), test_segment_annulation_tardive_conserve_la_sortie(), test_segment_detachee_erreur_technique_reste_un_echec(), segmentation_test() (+6 more)

### Community 116 - "BridgeServer"
Cohesion: 0.15
Nodes (5): Response, Dispatcher, finish(), collecting(), render_notes()

### Community 117 - "core/atlas.py"
Cohesion: 0.13
Nodes (11): Box, layout_boxes(), page_size(), _build(), export_atlas_pdf(), _from_template(), _label(), _north_arrow() (+3 more)

### Community 118 - "open_table"
Cohesion: 0.22
Nodes (4): find_file(), open_table(), _sibling(), test_open_table_zip()

### Community 119 - "require_field"
Cohesion: 0.07
Nodes (25): is_sensitive_field(), mask_sensitive(), sensitive_fields(), correlate(), correlation_pairs(), correlation_pvalue(), linear_fit(), pearson() (+17 more)

### Community 120 - "Zoning"
Cohesion: 0.27
Nodes (5): cache_paths(), cache_root(), read_cache_meta(), _write_cache(), test_cache_root_env_override()

### Community 121 - "format_number"
Cohesion: 0.33
Nodes (4): format_number(), range_labels(), test_format_number_francais(), test_range_labels()

### Community 122 - "run_to_project"
Cohesion: 0.06
Nodes (24): run_algorithm(), buffer(), dissolve(), extract(), fix_geometries(), _name(), overlay(), reproject_layer() (+16 more)

### Community 123 - "_rewrite"
Cohesion: 0.18
Nodes (18): _analysis_outside_validity(), _implicit_mask(), _read_bands(), _rewrite(), _rgb_mask_differs(), _rgb_without_photometric(), _set_pixel(), mutate() (+10 more)

### Community 125 - "contrast_ratio"
Cohesion: 0.22
Nodes (5): contrast_ratio(), readable_text_color(), relative_luminance(), test_contraste_extremes(), test_readable_text_color()

### Community 126 - "pyqgis.py"
Cohesion: 0.09
Nodes (11): blocking_calls(), risky_names(), _as_generator(), _details(), execute_pyqgis(), _failure(), _fetch(), _run_algorithm() (+3 more)

### Community 128 - "get_palette"
Cohesion: 0.29
Nodes (5): all_palettes(), get_palette(), test_get_palette_etiree(), test_get_palette_inconnue(), test_load_user_palettes_ignore_les_erreurs()

### Community 130 - "Provenance"
Cohesion: 0.16
Nodes (10): age_days(), describe_sources(), freshness(), prescan_sections(), Provenance, provenance_from_data(), test_age_never_negative_and_tolerates_garbage(), test_describe_multiple_sources_and_missing() (+2 more)

### Community 131 - "_build_preparation_step"
Cohesion: 0.33
Nodes (3): _build_preparation_step(), _read_aoi_geometry(), _reject()

### Community 132 - "describe_groups"
Cohesion: 0.33
Nodes (4): test_describe_basic(), test_describe_empty_and_single(), test_groups_sorted_by_sum(), test_to_float()

### Community 133 - "add_to_group"
Cohesion: 0.33
Nodes (3): add_to_group(), add_to_project(), obia_output_root()

### Community 136 - "policy.py"
Cohesion: 0.17
Nodes (5): spec_of(), ToolSpec, build_details(), make_confirmer(), confirm()

### Community 138 - "test_landcover_persist.py"
Cohesion: 0.05
Nodes (51): _altered_reread(), _edit_manifest(), _failing_close(), _failing_replace(), _failing_write(), _keep(), _kernel(), _manifest() (+43 more)

## Knowledge Gaps
- **40 isolated node(s):** `cynogis-server`, `metadata.txt (Cynogis Reunion-Mayotte 0.1.0)`, `1.2 Interdire les surfaces en EPSG:4326`, `1.5 Gestion des doubles comptes`, `1.6 Validation des geometries en entree` (+35 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1053 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **27 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ToolError` connect `ErrorCode` to `tools/webservices.py`, `common.py`, `_build_preparation_step`, `add_to_group`, `shapefiles.py`, `test_segment_landcover_tool.py`, `policy.py`, `test_landcover_segmentation_task.py`, `numpy`, `feature_request`, `JobManager`, `test_jobs.py`, `json`, `test_dispatcher.py`, `FakeExecutor`, `test_bridge_lifecycle.py`, `ProcessingExecutor`, `Schéma des paramètres`, `test_prepare_landcover_tool.py`, `test_landcover_guard.py`, `ToolRegistry`, `ToolError`, `test_job_lance_pendant_la_confirmation`, `qgis_pyqt_qtcore`, `_finish_detached_job`, `SegmentLandcover`, `jobs.py`, `test_detached_landcover_task.py`, `layers.py`, `find_source_file`, `tools/project_audit.py`, `_sources`, `AlgCall`, `render_map`, `fetch_wfs_layer`, `styling.py`, `clean_name`, `tools/proximity.py`, `prepare_expression`, `_status`, `BridgeServer`, `core/atlas.py`, `require_field`, `run_to_project`, `BridgeServer`, `pyqgis.py`?**
  _High betweenness centrality (0.087) - this node is a cross-community bridge._
- **Are the 116 inferred relationships involving `ToolError` (e.g. with `Response` and `BridgeServer`) actually correct?**
  _`ToolError` has 116 INFERRED edges - model-reasoned connections that need verification._
- **What connects `cynogis-server`, `metadata.txt (Cynogis Reunion-Mayotte 0.1.0)`, `1.2 Interdire les surfaces en EPSG:4326` to the rest of the system?**
  _40 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `tools/webservices.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06659056316590563 - nodes in this community are weakly interconnected._
- **Why does `ErrorCode` connect `ToolError` to `tools/webservices.py`, `common.py`, `_build_preparation_step`, `add_to_group`, `shapefiles.py`, `test_segment_landcover_tool.py`, `policy.py`, `test_landcover_segmentation_task.py`, `numpy`, `feature_request`, `JobManager`, `test_jobs.py`, `json`, `test_dispatcher.py`, `FakeExecutor`, `test_bridge_lifecycle.py`, `ProcessingExecutor`, `Schéma des paramètres`, `test_prepare_landcover_tool.py`, `test_landcover_guard.py`, `ErrorCode`, `ToolRegistry`, `test_job_lance_pendant_la_confirmation`, `qgis_pyqt_qtcore`, `_finish_detached_job`, `SegmentLandcover`, `jobs.py`, `test_detached_landcover_task.py`, `layers.py`, `find_source_file`, `tools/project_audit.py`, `_sources`, `AlgCall`, `render_map`, `fetch_wfs_layer`, `styling.py`, `clean_name`, `tools/proximity.py`, `prepare_expression`, `_status`, `_segmentation_manager`, `BridgeServer`, `core/atlas.py`, `require_field`, `run_to_project`, `BridgeServer`, `pyqgis.py`?**
  _High betweenness centrality (0.080) - this node is a cross-community bridge._
- **Are the 176 inferred relationships involving `ErrorCode` (e.g. with `decode_request()` and `_protocol_error()`) actually correct?**
  _`ErrorCode` has 176 INFERRED edges - model-reasoned connections that need verification._
- **Should `report.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10483870967741936 - nodes in this community are weakly interconnected._