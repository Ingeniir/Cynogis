# Graph Report - cynogis  (2026-11-27)

## Corpus Check
- 177 files · ~150,437 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 3)

## Summary
- 3274 nodes · 9680 edges · 139 communities (108 shown, 31 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 997 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5d09d2b4`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- BridgeError
- tools/webservices.py
- report.py
- common.py
- test_segment_landcover_tool.py
- test_landcover_prepare.py
- math
- Métriques paysagères
- Documentation projet
- contextlib
- test_persist_features.py
- test_landcover_segmentation_task.py
- numpy
- shapefile.py
- Coefficients de surface
- colors.py
- CynogisPlugin
- Rule
- check_surface_3d
- feature_request
- JobManager
- test_jobs.py
- collections_abc
- json
- test_project_audit.py
- Journal d'édition
- test_dispatcher.py
- AlgCall
- compute_breaks
- test_bridge_lifecycle.py
- json
- test_object_features.py
- dev_setup.py
- core/fielddata.py
- Résolution des recouvrements
- allocate
- test_detached_landcover_task.py
- Catalogue d'algorithmes
- core/impacts.py
- Distances
- core/project_audit.py
- Historique des styles
- persist.py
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
- ErrorCode
- run_cleanup_steps
- test_landcover_delineate.py
- test_landcover_merge.py
- test_job_lance_pendant_la_confirmation
- normalize
- jobs.py
- open_table
- run_qgis_integration.py
- landcover_step_tasks.py
- check_geometries
- dataclasses
- test_connection.py
- app.py
- CatalogClient
- Guide d'installation
- re
- Règles métier réglementaires
- core/landscape.py
- tools/project_audit.py
- pytest
- find_source_file
- Règles d'architecture
- test_referentials.py
- Adding a tool (@tool decorator, Param, docstring)
- describe_categorical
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
- render_map
- Phase 1 : Fiabilite des calculs de surface
- test_terrain.py
- Security rules (no bypass, no overwrite, no sensitive species/cadastral data)
- Phase 3 : Tracabilite et confidentialite
- BridgeError
- install.ps1
- regulatory_prescan
- styling.py
- build_plugin.py
- _Sampler
- _closer_parts
- Iface
- test_stats.py
- _status
- _segmentation_manager
- BridgeServer
- list_coefficients
- _only_fields
- tabular.py
- Zoning
- format_number
- run_to_project
- _rewrite
- segment.py
- RefusingTaskManager
- pyqgis.py
- list_style_options
- _tree
- FakeBridgeServer
- Provenance
- tools/terrain.py
- ping
- core/landcover.py
- Executor
- classes_for
- companion_paths
- Cynogis Plugin Icon (icon.svg)
- test_landcover_persist.py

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

## Communities (139 total, 31 thin omitted)

### Community 0 - "BridgeError"
Cohesion: 0.18
Nodes (15): BridgeResult, test_wait_job_annule_dans_qgis(), scenario(), install_client(), ScriptedClient, test_bridge_failure_does_not_confirm_stop(), test_cancel_waits_for_final_confirmation(), test_cleanup_error_is_not_reported_as_clean_cancellation() (+7 more)

### Community 1 - "tools/webservices.py"
Cohesion: 0.06
Nodes (46): is_natura2000_layer(), capabilities_url(), catalog(), check_url(), _child_text(), _children_text(), choose_crs(), _crs_list() (+38 more)

### Community 2 - "report.py"
Cohesion: 0.10
Nodes (20): build_html(), build_markdown(), _escape_cell(), _image_src(), normalize_sections(), normalize_table(), table_to_rows(), sections() (+12 more)

### Community 3 - "common.py"
Cohesion: 0.09
Nodes (14): Level, tool(), decorator(), Param, mentions_natura2000(), _allowed(), describe_algorithm(), list_algorithms() (+6 more)

### Community 4 - "test_segment_landcover_tool.py"
Cohesion: 0.05
Nodes (53): foreign_pyqgis_reason(), skip_if_foreign_pyqgis(), _run(), _segmentation(), test_prevalidation_sans_tache(), test_real_chaine_complete_jusqu_a_la_couche(), test_task_annulation_des_caracteristiques(), isolated_guard() (+45 more)

### Community 5 - "test_landcover_prepare.py"
Cohesion: 0.11
Nodes (32): _crs(), _DerivedControl, _read(), _rectangle(), _rgbi(), _run(), sample(), test_already_cancelled_preparation_creates_no_output() (+24 more)

### Community 6 - "math"
Cohesion: 0.10
Nodes (13): circularity(), dominance(), elongation(), fractal_dimension(), interpret_metrics(), mean_patch_size(), shannon_evenness(), shannon_index() (+5 more)

### Community 7 - "Métriques paysagères"
Cohesion: 0.09
Nodes (22): division_index(), edge_density(), effective_mesh_size(), largest_patch_index(), patch_density(), shape_index(), simpson_index(), summarize_patches() (+14 more)

### Community 8 - "Documentation projet"
Cohesion: 0.05
Nodes (49): Alignement de version (0.1.0, build_plugin --bump, test_version), Architecture deux processus (serveur MCP + plugin QGIS via pont TCP), Catalogue des outils (105 + 4 internes), Catalogue d'outils relayé et cache tools_cache.json, Compatibilité QGIS 3.38+ (Qt5) et 4.x (Qt6) via compat.py, Confidentialité : masquage des champs sensibles (privacy.py), Confirmation humaine DESTROY (register_detail_provider), ~/.cynogis/connection.json (découverte du pont) (+41 more)

### Community 10 - "test_persist_features.py"
Cohesion: 0.08
Nodes (26): case(), islands(), _islands_mask(), _prepare(), sample(), _texture(), _wkt(), _altered_reread() (+18 more)

### Community 11 - "test_landcover_segmentation_task.py"
Cohesion: 0.10
Nodes (40): _abort(), _aoi_wkb(), _blocking(), controlled_until_cancelled(), expect_busy(), guard_free(), isolated(), make_dispatcher() (+32 more)

### Community 12 - "numpy"
Cohesion: 0.15
Nodes (13): aoi_window(), _aoi_geometry(), _aoi_mask(), _check(), _dataset(), _json_number(), prepare_native_inputs(), _read_source() (+5 more)

### Community 13 - "shapefile.py"
Cohesion: 0.12
Nodes (14): truncate_field_names(), export_plan(), sidecar_messages(), sidecar_report(), SidecarReport, test_truncate_field_names_sans_doublon(), test_export_plan_renommage(), test_export_plan_type_non_supporte() (+6 more)

### Community 14 - "Coefficients de surface"
Cohesion: 0.09
Nodes (25): CoefficientSpec, compute_all(), coverage_ratio(), density(), floor_area_ratio(), footprint_ratio(), interpret(), _key() (+17 more)

### Community 15 - "colors.py"
Cohesion: 0.08
Nodes (22): contrast_ratio(), darken(), distinct_colors(), interpolate_ramp(), lighten(), mix(), parse_color(), relative_luminance() (+14 more)

### Community 19 - "feature_request"
Cohesion: 0.03
Nodes (77): Pacer, describe(), convert_area(), convert_length(), compute_coefficients(), _geometries(), landscape_metrics(), _load_zones() (+69 more)

### Community 20 - "JobManager"
Cohesion: 0.15
Nodes (4): Job, JobManager, test_jobmanager_double_finalization_error_fails_job(), test_cancel_all_continues_after_one_job_fails()

### Community 21 - "test_jobs.py"
Cohesion: 0.12
Nodes (42): PreparationCancelledError, _audited(), make(), make_obia(), _req(), test_annulation(), test_annulation_obia_detachee_attend_le_callback_reel(), test_annulation_pendant_une_pause() (+34 more)

### Community 22 - "collections_abc"
Cohesion: 0.10
Nodes (15): validate_colors(), all_palettes(), get_palette(), landscape_palette(), load_user_palettes(), register_palette(), resolve_colors(), validate_palette() (+7 more)

### Community 23 - "json"
Cohesion: 0.21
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

### Community 27 - "AlgCall"
Cohesion: 0.14
Nodes (11): AlgCall, FakeExecutor, _spy_manager(), generator(), test_apres_detachement_le_finisseur_n_est_plus_appele(), test_echec_de_fermeture_detache_reste_un_echec_technique(), generator(), test_sans_detachement_le_finisseur_normal_est_appele() (+3 more)

### Community 28 - "compute_breaks"
Cohesion: 0.13
Nodes (20): clean_values(), compute_breaks(), _dedupe(), equal_interval(), natural_breaks(), pretty_breaks(), quantile_breaks(), standard_deviation_breaks() (+12 more)

### Community 29 - "test_bridge_lifecycle.py"
Cohesion: 0.09
Nodes (32): critical(), fake_remove(), fake_write(), FakeDispatcher, FakeListener, FakeSocket, make_bridge(), patched() (+24 more)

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
Cohesion: 0.14
Nodes (11): parse_count(), parse_date(), parse_number(), read_csv(), standardize(), suggest_columns(), test_colonnes_kobo(), test_colonnes_terrain() (+3 more)

### Community 34 - "Résolution des recouvrements"
Cohesion: 0.14
Nodes (15): _comparable(), half_plane_corners(), needs_priority_field(), rank_records(), summarize_resolution(), records(), test_egalite_stable(), test_half_plane_centres_confondus() (+7 more)

### Community 35 - "allocate"
Cohesion: 0.25
Nodes (6): allocate(), unit_id(), test_allocation_egale_et_strate_vide(), test_allocation_impossible(), test_allocation_proportionnelle(), test_unit_id()

### Community 36 - "test_detached_landcover_task.py"
Cohesion: 0.05
Nodes (36): PrepareLandcover, PreparationConfig, acquire_landcover_guard(), release(), _application(), LandcoverPreparationTask, _FetchTask, _Handle (+28 more)

### Community 37 - "Catalogue d'algorithmes"
Cohesion: 0.16
Nodes (9): AlgorithmSpec, get_spec(), is_allowed(), _matches(), search_algorithms(), test_liste_blanche(), test_recherche_multi_termes(), test_recherche_par_categorie() (+1 more)

### Community 38 - "core/impacts.py"
Cohesion: 0.13
Nodes (10): build_table(), compare_variants(), direct_label(), ring_labels(), stake_weight(), _zones(), test_anneaux(), test_comparaison_variantes() (+2 more)

### Community 39 - "Distances"
Cohesion: 0.14
Nodes (12): distance_matrix(), nearest(), _order_key(), ordered_ring(), setback_status(), test_distance_matrix_cases_absentes(), test_nearest_egalite_reproductible(), test_nearest_k_et_distance_max() (+4 more)

### Community 40 - "core/project_audit.py"
Cohesion: 0.23
Nodes (8): build_sections(), duplicate_name_findings(), _finding(), add(), severity_counts(), verdict(), _yes_no(), audit_project()

### Community 41 - "Historique des styles"
Cohesion: 0.16
Nodes (6): StyleHistory, StyleSnapshot, test_history_derniere_couche(), test_history_ignore_xml_vide(), test_history_profondeur_limitee(), test_history_push_pop()

### Community 42 - "persist.py"
Cohesion: 0.12
Nodes (24): _load_features(), persist_delineation(), _snapshot(), _write_units(), _check(), _dataset(), _diagnostics(), _check_tables() (+16 more)

### Community 43 - "HABREF"
Cohesion: 0.17
Nodes (10): correspond(), Habitat, _index(), load_correspondences(), load_typology(), match_habitats(), test_correspondances(), test_load_typology_filtre_la_typologie() (+2 more)

### Community 44 - "Tests de style"
Cohesion: 0.10
Nodes (24): readable_text_color(), build_categories(), _lookup(), normalize_geometry(), _number(), validate_labels(), validate_symbol(), test_readable_text_color() (+16 more)

### Community 45 - "core/stakes.py"
Cohesion: 0.18
Nodes (12): Criterion, level_for(), level_number(), Override, parse_criteria(), parse_overrides(), parse_thresholds(), score() (+4 more)

### Community 46 - "core/zoning.py"
Cohesion: 0.24
Nodes (5): bbox_covers(), should_replace_cache(), status(), test_bbox_rules(), test_statut()

### Community 47 - "Schéma des paramètres"
Cohesion: 0.19
Nodes (9): _check(), object_schema(), _type_ok(), validate_params(), test_defaults_applied(), test_integer_float_coerced(), test_invalid(), test_items_enum() (+1 more)

### Community 48 - "logging"
Cohesion: 0.33
Nodes (3): QgsLogHandler, setup_logging(), teardown_logging()

### Community 49 - "core/taxref.py"
Cohesion: 0.18
Nodes (11): _columns(), match_taxa(), name_key(), read_statuses(), Statuses, Taxon, listed(), _values() (+3 more)

### Community 50 - "test_fields.py"
Cohesion: 0.11
Nodes (18): coerce_record(), coerce_value(), FieldType, _parse_date(), resolve_type(), sanitize_field_name(), test_coerce_record_champ_inconnu_strict(), test_coerce_record_non_strict() (+10 more)

### Community 51 - "Tests zonage"
Cohesion: 0.18
Nodes (6): getfeature_url(), test_freshness(), test_getfeature_url_first_page_has_no_startindex(), test_getfeature_url_pagination_and_cql(), test_read_cache_meta_rejects_bad_files(), test_url_getfeature()

### Community 52 - "test_prepare_landcover_tool.py"
Cohesion: 0.16
Nodes (33): abort_test_process(), environment(), final_response(), done(), make_geotiff(), params(), patched(), _plain() (+25 more)

### Community 53 - "PreparationControl"
Cohesion: 0.07
Nodes (22): SegmentLandcover, DelineationCancelledError, FeatureExtractionCancelledError, FeatureExtractionControl, PreparationControl, SegmentationCancelledError, SegmentationControl, LandcoverSegmentationTask (+14 more)

### Community 54 - "Feuille de route"
Cohesion: 0.13
Nodes (13): Feuille de route Cynogis, Jalons, Phase 0 : Outillage du developpement, Phase 4 : Specificites de Mayotte (Chido, Fani Maore, cadastre), Phase 5 : Modules metier (EEE, ERC, FRAGSTATS, habitats), Phase 0 : Outillage du développement (prérequis), Phase 1 : Fiabilité des calculs de surface (priorité critique), Phase 2 : Robustesse réglementaire (pré-diagnostic) (+5 more)

### Community 55 - "test_landcover_guard.py"
Cohesion: 0.19
Nodes (16): expect_busy(), in_thread(), is_free(), isolated_property(), patched(), step(), test_executor_addtask_refusal_releases_guard(), test_executor_constructor_failure_releases_guard() (+8 more)

### Community 56 - "ErrorCode"
Cohesion: 0.04
Nodes (59): ToolResult, describe_summary(), ToolError, clean_name(), unique_path(), looks_like_mojibake(), size_messages(), export_atlas_pdf() (+51 more)

### Community 57 - "test_landcover_segment.py"
Cohesion: 0.11
Nodes (34): segment_rgb(), SlicConfig, assert_contract(), forbidden_slic(), irregular_mask_with_hole(), raises(), random_rgb(), rng() (+26 more)

### Community 58 - "ToolRegistry"
Cohesion: 0.09
Nodes (9): Dispatcher, finish(), collecting(), PermissionPolicy, spec_of(), ToolRegistry, ToolSpec, Env (+1 more)

### Community 59 - "ErrorCode"
Cohesion: 0.09
Nodes (19): ErrorCode, write_document(), write_pdf(), _build_preparation_step(), _build_segmentation_step(), _checked_parent(), delineate_landcover(), extract_landcover_features() (+11 more)

### Community 60 - "run_cleanup_steps"
Cohesion: 0.11
Nodes (6): run_cleanup_steps(), test_cleanup_accepts_empty_sequence(), test_cleanup_collects_multiple_errors(), test_cleanup_continues_after_failure(), test_cleanup_does_not_swallow_process_interruptions(), test_cleanup_executes_every_step_in_order()

### Community 61 - "test_landcover_delineate.py"
Cohesion: 0.14
Nodes (19): DelineationControl, _run_features(), _band(), _delineate(), Recorder, test_caracteristiques_controle_de_type_incorrect(), test_double_echec_de_vectorisation_nettoie(), test_double_unite_morcelee_refusee() (+11 more)

### Community 62 - "test_landcover_merge.py"
Cohesion: 0.14
Nodes (12): merge_segments(), MergeResult, _merge(), _tables(), test_arete_inconnue_refusee(), test_egalite_de_couleur_frontiere_la_plus_longue(), test_ilot_isole_conserve(), test_independance_de_l_ordre() (+4 more)

### Community 63 - "test_job_lance_pendant_la_confirmation"
Cohesion: 0.10
Nodes (13): note(), boucle(), calcul(), effacer(), erreur_avant(), job_invalide(), lecture(), mesure_invalide() (+5 more)

### Community 64 - "normalize"
Cohesion: 0.24
Nodes (5): normalize(), to_ascii(), test_clean_name(), test_normalize(), test_unique_path_never_overwrites()

### Community 65 - "jobs.py"
Cohesion: 0.11
Nodes (16): DetachedJobOutcome, _detail_text(), _finish_detached_job(), Pause, render_notes(), run_now(), test_outcome_annulation_tardive_conserve_le_repertoire(), test_outcome_details_de_l_erreur_principale_prioritaires() (+8 more)

### Community 66 - "open_table"
Cohesion: 0.22
Nodes (4): find_file(), open_table(), _sibling(), test_open_table_zip()

### Community 67 - "run_qgis_integration.py"
Cohesion: 0.13
Nodes (13): new_token(), remove_connection_file(), write_connection_file(), remove_and_release_connection(), bootstrap(), build_bundle(), command(), _fail() (+5 more)

### Community 68 - "landcover_step_tasks.py"
Cohesion: 0.16
Nodes (5): _absolute_paths(), DelineateLandcover, ExtractLandcoverFeatures, LandcoverStepTask, _run_delineation()

### Community 69 - "check_geometries"
Cohesion: 0.29
Nodes (3): check_geometries(), _error_kind(), geometry_report()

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

### Community 76 - "Règles métier réglementaires"
Cohesion: 0.22
Nodes (5): 2.1 Fichier de configuration des seuils, 2.3 Exclure Natura 2000, 2.4/2.5 Zonages Reunion et Mayotte, 2.6 Pre-diagnostic 100 % deterministe, Phase 2 : Robustesse reglementaire (pre-diagnostic)

### Community 77 - "core/landscape.py"
Cohesion: 0.09
Nodes (17): apply_mapping(), get_class(), LandscapeClass, merge_nomenclature(), ndvi_deviation(), ndvi_range(), register(), score_match() (+9 more)

### Community 78 - "tools/project_audit.py"
Cohesion: 0.06
Nodes (33): detect_territory(), Territory, _overview_extent(), clean_number(), crs_info(), enum_name(), extent_wgs84(), file_format() (+25 more)

### Community 79 - "pytest"
Cohesion: 0.08
Nodes (39): LandcoverConfig, resolve_output_parent(), validate_nir_band(), validate_rgb_bands(), _alias(), root(), test_aoi_window(), test_aoi_window_outside_raster() (+31 more)

### Community 80 - "find_source_file"
Cohesion: 0.13
Nodes (9): find_source_file(), referentials_directory(), Source, sources_for(), _open(), test_fichier_cirad_sous_son_nom_d_origine(), test_find_source_file(), test_find_source_file_dossier_absent() (+1 more)

### Community 81 - "Règles d'architecture"
Cohesion: 0.33
Nodes (4): Bridge protocol v1 (JSON-lines + token), ~/.cynogis/connection.json discovery file, Cynogis (CLAUDE.md working rules), ~/.cynogis/tools_cache.json catalogue cache

### Community 82 - "test_referentials.py"
Cohesion: 0.13
Nodes (18): _covers(), is_agricultural(), map_cirad(), map_feature(), map_ocsge(), _segments(), test_cirad_974_2020_ombre_et_code_inconnu(), test_cirad_974_2020_par_code() (+10 more)

### Community 83 - "Adding a tool (@tool decorator, Param, docstring)"
Cohesion: 0.40
Nodes (4): Adding a tool (@tool decorator, Param, docstring), Edit buffer + core/edits.py JOURNAL, core/jobs.py::note warnings from shared helpers, Territory CRS: Reunion EPSG:2975, Mayotte EPSG:4471

### Community 84 - "describe_categorical"
Cohesion: 0.29
Nodes (4): describe_categorical(), describe_groups(), test_categorical_entropy(), test_groups_sorted_by_sum()

### Community 85 - "math"
Cohesion: 0.09
Nodes (23): correlate(), correlation_pairs(), correlation_pvalue(), describe_full(), interpret_shape(), kurtosis(), linear_fit(), pearson() (+15 more)

### Community 86 - "_sources"
Cohesion: 0.22
Nodes (6): service_label(), _bbox_wgs84(), _cached_source(), Source, _sources(), _wfs_features()

### Community 89 - "make_confirmer"
Cohesion: 0.33
Nodes (3): build_details(), make_confirmer(), confirm()

### Community 99 - "render_map"
Cohesion: 0.14
Nodes (4): render_map(), _overview_map(), _project_facts(), _raster_facts()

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
Cohesion: 0.18
Nodes (8): main(), BridgeError, QgisBridgeClient, FakeClient, test_client_reponse_illisible(), scenario(), test_wait_job_delai_depasse(), test_wait_job_interroge_jusqu_au_resultat()

### Community 107 - "regulatory_prescan"
Cohesion: 0.20
Nodes (6): assess(), for_territory(), zoning_state(), regulatory_prescan(), test_par_territoire(), test_pre_diagnostic()

### Community 108 - "styling.py"
Cohesion: 0.09
Nodes (19): to_float(), _apply(), apply_categorized_style(), apply_graduated_style(), apply_landscape_style(), apply_single_style(), _categorized(), _distinct_values() (+11 more)

### Community 109 - "build_plugin.py"
Cohesion: 0.26
Nodes (6): build_zip(), bump_version(), main(), read_metadata(), write_repository(), write_version()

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
Cohesion: 0.16
Nodes (14): _segment_step(), _segmentation_manager(), generator(), test_segment_annulation_attend_le_callback_et_reste_idempotente(), test_segment_annulation_depuis_qgis_sans_demande(), test_segment_annulation_tardive_conserve_la_sortie(), test_segment_detachee_erreur_technique_reste_un_echec(), segmentation_test() (+6 more)

### Community 119 - "tabular.py"
Cohesion: 0.13
Nodes (10): is_sensitive_field(), mask_sensitive(), sensitive_fields(), field_type_name(), correlation_matrix(), _field_kind(), _is_empty(), profile_table() (+2 more)

### Community 120 - "Zoning"
Cohesion: 0.15
Nodes (10): cache_matches(), cache_meta(), cache_paths(), cache_root(), _inpn(), read_cache_meta(), Zoning, _write_cache() (+2 more)

### Community 121 - "format_number"
Cohesion: 0.33
Nodes (4): format_number(), range_labels(), test_format_number_francais(), test_range_labels()

### Community 122 - "run_to_project"
Cohesion: 0.06
Nodes (24): expression_context(), get_vector_layer(), prepare_expression(), _isopleths(), kernel_density_points(), _delete_field_details(), _merge_details(), export_table() (+16 more)

### Community 123 - "_rewrite"
Cohesion: 0.16
Nodes (19): _analysis_outside_validity(), _implicit_mask(), _other_crs(), _read_bands(), _rewrite(), _rgb_mask_differs(), _rgb_without_photometric(), _set_pixel() (+11 more)

### Community 124 - "segment.py"
Cohesion: 0.25
Nodes (3): _masked_gaussian(), _positive_float(), test_masked_gaussian_ignore_l_exterieur_et_conserve_une_couleur_uniforme()

### Community 126 - "pyqgis.py"
Cohesion: 0.09
Nodes (11): blocking_calls(), risky_names(), _as_generator(), _details(), execute_pyqgis(), _failure(), _fetch(), _run_algorithm() (+3 more)

### Community 127 - "list_style_options"
Cohesion: 0.29
Nodes (4): describe_palettes(), describe_options(), list_style_options(), test_describe_options_contenu()

### Community 130 - "Provenance"
Cohesion: 0.16
Nodes (10): age_days(), describe_sources(), freshness(), prescan_sections(), Provenance, provenance_from_data(), test_age_never_negative_and_tolerates_garbage(), test_describe_multiple_sources_and_missing() (+2 more)

### Community 131 - "tools/terrain.py"
Cohesion: 0.12
Nodes (11): unique_field_name(), get_raster_layer(), import_field_data(), _read(), classify_slope(), derive_terrain(), _flow_accumulation(), list_slope_classes() (+3 more)

### Community 133 - "core/landcover.py"
Cohesion: 0.17
Nodes (6): DelineationConfig, _validate_number(), test_annulation_specifique(), test_config_bornes_acceptees(), test_config_refusee(), test_etapes_chemins_absolus()

### Community 135 - "classes_for"
Cohesion: 0.17
Nodes (8): classes_for(), validate_codes(), check_rules(), list_landscape_classes(), test_classes_for_territoire_inconnu(), test_classes_specifiques_territoire(), test_validate_codes(), test_tables_coherentes_avec_la_nomenclature()

### Community 138 - "test_landcover_persist.py"
Cohesion: 0.05
Nodes (51): _altered_reread(), _edit_manifest(), _failing_close(), _failing_replace(), _failing_write(), _full_aoi(), _keep(), _kernel() (+43 more)

## Knowledge Gaps
- **40 isolated node(s):** `cynogis-server`, `metadata.txt (Cynogis Reunion-Mayotte 0.1.0)`, `1.2 Interdire les surfaces en EPSG:4326`, `1.5 Gestion des doubles comptes`, `1.6 Validation des geometries en entree` (+35 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1055 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **31 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ToolError` connect `ErrorCode` to `tools/webservices.py`, `common.py`, `tools/terrain.py`, `test_segment_landcover_tool.py`, `test_landcover_segmentation_task.py`, `feature_request`, `JobManager`, `test_jobs.py`, `json`, `test_dispatcher.py`, `AlgCall`, `test_bridge_lifecycle.py`, `test_detached_landcover_task.py`, `Schéma des paramètres`, `test_prepare_landcover_tool.py`, `test_landcover_guard.py`, `ToolRegistry`, `ErrorCode`, `test_job_lance_pendant_la_confirmation`, `jobs.py`, `check_geometries`, `tools/project_audit.py`, `find_source_file`, `_sources`, `render_map`, `test_terrain.py`, `styling.py`, `_status`, `BridgeServer`, `tabular.py`, `run_to_project`, `pyqgis.py`?**
  _High betweenness centrality (0.102) - this node is a cross-community bridge._
- **Are the 116 inferred relationships involving `ToolError` (e.g. with `Response` and `BridgeServer`) actually correct?**
  _`ToolError` has 116 INFERRED edges - model-reasoned connections that need verification._
- **What connects `cynogis-server`, `metadata.txt (Cynogis Reunion-Mayotte 0.1.0)`, `1.2 Interdire les surfaces en EPSG:4326` to the rest of the system?**
  _40 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `tools/webservices.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05822784810126582 - nodes in this community are weakly interconnected._
- **Why does `ErrorCode` connect `ErrorCode` to `tools/webservices.py`, `common.py`, `tools/terrain.py`, `test_segment_landcover_tool.py`, `test_landcover_segmentation_task.py`, `feature_request`, `JobManager`, `test_jobs.py`, `json`, `test_dispatcher.py`, `AlgCall`, `test_bridge_lifecycle.py`, `test_detached_landcover_task.py`, `Schéma des paramètres`, `test_prepare_landcover_tool.py`, `test_landcover_guard.py`, `ErrorCode`, `ToolRegistry`, `test_job_lance_pendant_la_confirmation`, `jobs.py`, `check_geometries`, `tools/project_audit.py`, `find_source_file`, `render_map`, `test_terrain.py`, `styling.py`, `_status`, `_segmentation_manager`, `BridgeServer`, `tabular.py`, `run_to_project`, `pyqgis.py`?**
  _High betweenness centrality (0.086) - this node is a cross-community bridge._
- **Are the 176 inferred relationships involving `ErrorCode` (e.g. with `decode_request()` and `_protocol_error()`) actually correct?**
  _`ErrorCode` has 176 INFERRED edges - model-reasoned connections that need verification._
- **Should `report.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10483870967741936 - nodes in this community are weakly interconnected._