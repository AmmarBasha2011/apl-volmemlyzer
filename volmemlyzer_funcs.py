"""مولّد تلقائياً — مكتبة volmemlyzer لـ APL.

مكتبة volmemlyzer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية volmemlyzer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VOLMEMLYZER_FUNCS = {
    "فولميمليزير_اناليسيس_وفيرفيو_اناليسيس": "volmemlyzer.analysis.OverviewAnalysis",
    "فولميمليزير_اناليسيس_وفيرفيو_اناليسيس_ستيب_0_بيرينجس": "volmemlyzer.analysis.OverviewAnalysis.step0_bearings",
    "فولميمليزير_اناليسيس_وفيرفيو_اناليسيس_ستيب_1_بروسيسيس": "volmemlyzer.analysis.OverviewAnalysis.step1_processes",
    "فولميمليزير_اناليسيس_وفيرفيو_اناليسيس_ستيب_2_ينجيكتيونس": "volmemlyzer.analysis.OverviewAnalysis.step2_injections",
    "فولميمليزير_اناليسيس_وفيرفيو_اناليسيس_ستيب_3_نيتورك": "volmemlyzer.analysis.OverviewAnalysis.step3_network",
    "فولميمليزير_اناليسيس_وفيرفيو_اناليسيس_ستيب_4_بيرسيستينك": "volmemlyzer.analysis.OverviewAnalysis.step4_persistence",
    "فولميمليزير_اناليسيس_وفيرفيو_اناليسيس_شغّل_ستيبس": "volmemlyzer.analysis.OverviewAnalysis.run_steps",
    "فولميمليزير_بلوجينس_بارس_ينتريس": "volmemlyzer.plugins.parse_entries",
    "فولميمليزير_بلوجينس_بويلد_ريجيستري": "volmemlyzer.plugins.build_registry",
    "فولميمليزير_بيبيلين_بيبيلين": "volmemlyzer.pipeline.Pipeline",
    "فولميمليزير_بيبيلين_بيبيلين_تشيك_ذاكرة_مؤقتة": "volmemlyzer.pipeline.Pipeline.check_cache",
    "فولميمليزير_بيبيلين_بيبيلين_شغّل_اناليسيس_ستيبس": "volmemlyzer.pipeline.Pipeline.run_analysis_steps",
    "فولميمليزير_بيبيلين_بيبيلين_شغّل_بلوجين_راو": "volmemlyzer.pipeline.Pipeline.run_plugin_raw",
    "فولميمليزير_بيبيلين_بيبيلين_شغّل_يكستراكت_فيتوريس": "volmemlyzer.pipeline.Pipeline.run_extract_features",
    "فولميمليزير_تيرمينال_UI_تيرمينال_UI": "volmemlyzer.terminalUI.TerminalUI",
    "فولميمليزير_تيرمينال_UI_تيرمينال_UI_بانير": "volmemlyzer.terminalUI.TerminalUI.banner",
    "فولميمليزير_تيرمينال_UI_تيرمينال_UI_تابل": "volmemlyzer.terminalUI.TerminalUI.table",
    "فولميمليزير_تيرمينال_UI_تيرمينال_UI_ساف_نص": "volmemlyzer.terminalUI.TerminalUI.save_text",
    "فولميمليزير_تيرمينال_UI_تيرمينال_UI_سوبسيكتيون": "volmemlyzer.terminalUI.TerminalUI.subsection",
    "فولميمليزير_تيرمينال_UI_تيرمينال_UI_سيكتيون": "volmemlyzer.terminalUI.TerminalUI.section",
    "فولميمليزير_تيرمينال_UI_تيرمينال_UI_سينتير": "volmemlyzer.terminalUI.TerminalUI.center",
    "فولميمليزير_تيرمينال_UI_تيرمينال_UI_كف": "volmemlyzer.terminalUI.TerminalUI.kv",
    "فولميمليزير_تيرمينال_UI_تيرمينال_UI_كونسول": "volmemlyzer.terminalUI.TerminalUI.console",
    "فولميمليزير_تيرمينال_UI_تيرمينال_UI_نوت": "volmemlyzer.terminalUI.TerminalUI.note",
    "فولميمليزير_تيرمينال_UI_تيرمينال_UI_يكسبورت_نص": "volmemlyzer.terminalUI.TerminalUI.export_text",
    "فولميمليزير_رونير_فول_رونير": "volmemlyzer.runner.VolRunner",
    "فولميمليزير_رونير_فول_رونير_بويلد_كوماند": "volmemlyzer.runner.VolRunner.build_command",
    "فولميمليزير_رونير_فول_رونير_جلب_فيرسيون": "volmemlyzer.runner.VolRunner.get_version",
    "فولميمليزير_رونير_فول_رونير_ريسولف_فولاتيليتي_كوماند": "volmemlyzer.runner.VolRunner.resolve_volatility_command",
    "فولميمليزير_رونير_فول_رونير_شغّل_بلوجين": "volmemlyzer.runner.VolRunner.run_plugin",
    "فولميمليزير_رونير_فول_رونير_قائمة_بلوجينس": "volmemlyzer.runner.VolRunner.list_plugins",
    "فولميمليزير_كلي_بريبارس_علم_لينتس": "volmemlyzer.cli.preparse_flag_lints",
    "فولميمليزير_كلي_بويلد_بارسير": "volmemlyzer.cli.build_parser",
    "فولميمليزير_كلي_شو_هيلب": "volmemlyzer.cli.show_help",
    "فولميمليزير_كلي_مين": "volmemlyzer.cli.main",
    "فولميمليزير_كلي_هاندل_ارجس": "volmemlyzer.cli.handle_args",
    "فولميمليزير_كلي_هاندل_اناليسيس": "volmemlyzer.cli.handle_analysis",
    "فولميمليزير_كلي_هاندل_شغّل": "volmemlyzer.cli.handle_run",
    "فولميمليزير_كلي_هاندل_فيتوريس": "volmemlyzer.cli.handle_features",
    "فولميمليزير_كلي_هاندل_قائمة": "volmemlyzer.cli.handle_list",
    "فولميمليزير_كور_اكتيون_نتيجة": "volmemlyzer.core.ActionResult",
    "فولميمليزير_كور_بلوجين_سبيك": "volmemlyzer.core.PluginSpec",
    "فولميمليزير_كور_بلوجين_شغّل_نتيجة": "volmemlyzer.core.PluginRunResult",
    "فولميمليزير_كور_فيتور_رو": "volmemlyzer.core.FeatureRow",
    "فولميمليزير_كور_يكستراكت_نتيجة": "volmemlyzer.core.ExtractResult",
    "فولميمليزير_كونفيرتيرس_بيك_كونفيرسيون": "volmemlyzer.converters.pick_conversion",
    "فولميمليزير_كونفيرتيرس_كونفيرت_ارتيفاكت": "volmemlyzer.converters.convert_artifact",
    "فولميمليزير_وتيليتيس_إلى_بويلتين": "volmemlyzer.utilities.to_builtin",
    "فولميمليزير_وتيليتيس_اكتب_جسون": "volmemlyzer.utilities.write_json",
    "فولميمليزير_وتيليتيس_اكتب_كسف": "volmemlyzer.utilities.write_csv",
    "فولميمليزير_وتيليتيس_تشيب_يماج_هاش": "volmemlyzer.utilities.cheap_image_hash",
    "فولميمليزير_وتيليتيس_جد_ارتيفاكت": "volmemlyzer.utilities.find_artifact",
    "فولميمليزير_وتيليتيس_جسونل_إلى_جسون": "volmemlyzer.utilities.jsonl_to_json",
    "فولميمليزير_وتيليتيس_جلب_ديبث": "volmemlyzer.utilities.get_depth",
    "فولميمليزير_وتيليتيس_حرف_ينتروبي": "volmemlyzer.utilities.char_entropy",
    "فولميمليزير_وتيليتيس_حمّل_جسون_ريكوردس": "volmemlyzer.utilities.load_json_records",
    "فولميمليزير_وتيليتيس_حمّل_ريكوردس_أي": "volmemlyzer.utilities.load_records_any",
    "فولميمليزير_وتيليتيس_رينديرير_إلى_يكست": "volmemlyzer.utilities.renderer_to_ext",
    "فولميمليزير_وتيليتيس_شانون_ينتروبي": "volmemlyzer.utilities.shannon_entropy",
    "فولميمليزير_وتيليتيس_قائمة_ينتروبي": "volmemlyzer.utilities.list_entropy",
    "فولميمليزير_وتيليتيس_كانونيكال_مسار_مفتاح": "volmemlyzer.utilities.canonical_path_key",
    "فولميمليزير_وتيليتيس_كسف_إلى_جسون": "volmemlyzer.utilities.csv_to_json",
    "فولميمليزير_وتيليتيس_نوت_سيستيم_مسار": "volmemlyzer.utilities.not_system_path",
    "فولميمليزير_وتيليتيس_هل_سوسبيسياوس_مسار": "volmemlyzer.utilities.is_suspicious_path",
    "فولميمليزير_وتيليتيس_هل_نون_اسي": "volmemlyzer.utilities.is_non_ascii",
    "فولميمليزير_يكستراكتور_ريجيستري_يكستراكتور_ريجيستري": "volmemlyzer.extractor_registry.ExtractorRegistry",
    "فولميمليزير_يكستراكتور_ريجيستري_يكستراكتور_ريجيستري_توبو_ليرس": "volmemlyzer.extractor_registry.ExtractorRegistry.topo_layers",
    "فولميمليزير_يكستراكتور_ريجيستري_يكستراكتور_ريجيستري_جلب": "volmemlyzer.extractor_registry.ExtractorRegistry.get",
    "فولميمليزير_يكستراكتور_ريجيستري_يكستراكتور_ريجيستري_ريجيستير": "volmemlyzer.extractor_registry.ExtractorRegistry.register",
    "فولميمليزير_يكستراكتور_ريجيستري_يكستراكتور_ريجيستري_سبيكس": "volmemlyzer.extractor_registry.ExtractorRegistry.specs",
    "فولميمليزير_يكستراكتور_ريجيستري_يكستراكتور_ريجيستري_ناميس": "volmemlyzer.extractor_registry.ExtractorRegistry.names",
    "فولميمليزير_يكستراكتور_ريجيستري_يكستراكتور_ريجيستري_يملك": "volmemlyzer.extractor_registry.ExtractorRegistry.has",
    "فولميمليزير_يكستراكتور_ريجيستري_يكستراكتور_فونك": "volmemlyzer.extractor_registry.ExtractorFunc",
    "فولميمليزير_يكستراكتورس_يكستراكت_إحصاءات_فيتوريس": "volmemlyzer.extractors.extract_statistics_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_امكاتش_فيتوريس": "volmemlyzer.extractors.extract_amcache_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_بروسيسغوستينج_فيتوريس": "volmemlyzer.extractors.extract_processghosting_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_بريفيليجيس_فيتوريس": "volmemlyzer.extractors.extract_privileges_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_بستري_فيتوريس": "volmemlyzer.extractors.extract_pstree_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_بسكان_فيتوريس": "volmemlyzer.extractors.extract_psscan_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_بسكسفيو_فيتوريس": "volmemlyzer.extractors.extract_psxview_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_بسليست_فيتوريس": "volmemlyzer.extractors.extract_pslist_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_بولسكانير_فيتوريس": "volmemlyzer.extractors.extract_poolscanner_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_بيجبولس_فيتوريس": "volmemlyzer.extractors.extract_bigpools_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_تيميرس_فيتوريس": "volmemlyzer.extractors.extract_timers_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_ثردسكان_فيتوريس": "volmemlyzer.extractors.extract_thrdscan_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_ثريدس_فيتوريس": "volmemlyzer.extractors.extract_threads_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_جوبلينكس_فيتوريس": "volmemlyzer.extractors.extract_joblinks_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_جيتسيدس_فيتوريس": "volmemlyzer.extractors.extract_getsids_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_جيتسيرفيسيسيدس_فيتوريس": "volmemlyzer.extractors.extract_getservicesids_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_دريفيرسكان_فيتوريس": "volmemlyzer.extractors.extract_driverscan_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_دريفيرمودول_فيتوريس": "volmemlyzer.extractors.extract_drivermodule_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_دريفيريرب_فيتوريس": "volmemlyzer.extractors.extract_driverirp_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_دليست_فيتوريس": "volmemlyzer.extractors.extract_dlllist_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_دومبفيليس_فيتوريس": "volmemlyzer.extractors.extract_dumpfiles_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_ديسكسكان_فيتوريس": "volmemlyzer.extractors.extract_deskscan_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_ديفيسيتري_فيتوريس": "volmemlyzer.extractors.extract_devicetree_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_ريجيستري_امكاتش_فيتوريس": "volmemlyzer.extractors.extract_registry_amcache_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_ريجيستري_برينتكي_فيتوريس": "volmemlyzer.extractors.extract_registry_printkey_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_ريجيستري_جيتسيلراوتين_فيتوريس": "volmemlyzer.extractors.extract_registry_getcellroutine_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_ريجيستري_ستشيدوليد_تاسكس_فيتوريس": "volmemlyzer.extractors.extract_registry_scheduled_tasks_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_ريجيستري_سيرتيفيكاتيس_فيتوريس": "volmemlyzer.extractors.extract_registry_certificates_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_ريجيستري_هيفيسكان_فيتوريس": "volmemlyzer.extractors.extract_registry_hivescan_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_ريجيستري_هيفيليست_فيتوريس": "volmemlyzer.extractors.extract_registry_hivelist_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_ريجيستري_وسيراسيست_فيتوريس": "volmemlyzer.extractors.extract_registry_userassist_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_ستشيدوليدوليد_تاسكس_فيتوريس": "volmemlyzer.extractors.extract_scheduleduled_tasks_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_سدت_فيتوريس": "volmemlyzer.extractors.extract_ssdt_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_سفكديف_فيتوريس": "volmemlyzer.extractors.extract_svcdiff_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_سفكسكان_فيتوريس": "volmemlyzer.extractors.extract_svcscan_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_سفكليست_فيتوريس": "volmemlyzer.extractors.extract_svclist_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_سكيليتون_مفتاح_فيتوريس": "volmemlyzer.extractors.extract_skeleton_key_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_سوسبيسياوس_ثريدس_فيتوريس": "volmemlyzer.extractors.extract_suspicious_threads_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_سوسبينديد_ثريدس_فيتوريس": "volmemlyzer.extractors.extract_suspended_threads_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_سيسيونس_فيتوريس": "volmemlyzer.extractors.extract_sessions_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_سيملينكسكان_فيتوريس": "volmemlyzer.extractors.extract_symlinkscan_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_شيمكاتش_فيتوريس": "volmemlyzer.extractors.extract_shimcache_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_فادوالك_فيتوريس": "volmemlyzer.extractors.extract_vadwalk_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_فادينفو_فيتوريس": "volmemlyzer.extractors.extract_vadinfo_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_فيرتماب_فيتوريس": "volmemlyzer.extractors.extract_virtmap_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_فيرينفو_فيتوريس": "volmemlyzer.extractors.extract_verinfo_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_فيليسكان_فيتوريس": "volmemlyzer.extractors.extract_filescan_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_كالباكس_فيتوريس": "volmemlyzer.extractors.extract_callbacks_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_كراشينفو_فيتوريس": "volmemlyzer.extractors.extract_crashinfo_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_كمدسكان_فيتوريس": "volmemlyzer.extractors.extract_cmdscan_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_كمدلين_فيتوريس": "volmemlyzer.extractors.extract_cmdline_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_كونسوليس_فيتوريس": "volmemlyzer.extractors.extract_consoles_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_لدرمودوليس_فيتوريس": "volmemlyzer.extractors.extract_ldrmodules_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_مالفيند_فيتوريس": "volmemlyzer.extractors.extract_malfind_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_مبرسكان_فيتوريس": "volmemlyzer.extractors.extract_mbrscan_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_موتانتسكان_فيتوريس": "volmemlyzer.extractors.extract_mutantscan_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_مودسكان_فيتوريس": "volmemlyzer.extractors.extract_modscan_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_مودوليس_فيتوريس": "volmemlyzer.extractors.extract_modules_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_ميماب_فيتوريس": "volmemlyzer.extractors.extract_memmap_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_نوافذ_فيتوريس": "volmemlyzer.extractors.extract_windows_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_نيتستات_فيتوريس": "volmemlyzer.extractors.extract_netstat_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_نيتسكان_فيتوريس": "volmemlyzer.extractors.extract_netscan_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_هاندليس_فيتوريس": "volmemlyzer.extractors.extract_handles_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_هولو_بروسيسيس_فيتوريس": "volmemlyzer.extractors.extract_hollow_processes_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_ورفان_كيرنيل_ثريدس_فيتوريس": "volmemlyzer.extractors.extract_orphan_kernel_threads_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_ونلوديدمودوليس_فيتوريس": "volmemlyzer.extractors.extract_unloadedmodules_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_ونهوكيد_سيستيم_كالس_فيتوريس": "volmemlyzer.extractors.extract_unhooked_system_calls_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_وين_معلومات_فيتوريس": "volmemlyzer.extractors.extract_winInfo_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_ويندوستاتيونس_فيتوريس": "volmemlyzer.extractors.extract_windowstations_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_يات_فيتوريس": "volmemlyzer.extractors.extract_iat_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_يتوباتش_فيتوريس": "volmemlyzer.extractors.extract_etwpatch_features",
    "فولميمليزير_يكستراكتورس_يكستراكت_ينفارس_فيتوريس": "volmemlyzer.extractors.extract_envars_features",
}

VOLMEMLYZER_CONSTS = {
    "فولميمليزير_تيرمينال_UI_تيرمينال_UI_COLOR_HIGH": "volmemlyzer.terminalUI.TerminalUI.COLOR_HIGH",
    "فولميمليزير_تيرمينال_UI_تيرمينال_UI_COLOR_LOW": "volmemlyzer.terminalUI.TerminalUI.COLOR_LOW",
    "فولميمليزير_تيرمينال_UI_تيرمينال_UI_COLOR_MED": "volmemlyzer.terminalUI.TerminalUI.COLOR_MED",
    "فولميمليزير_تيرمينال_UI_تيرمينال_UI_COLOR_افتراضي": "volmemlyzer.terminalUI.TerminalUI.COLOR_DEFAULT",
    "فولميمليزير_تيرمينال_UI_تيرمينال_UI_RICH_BOX": "volmemlyzer.terminalUI.TerminalUI.RICH_BOX",
    "فولميمليزير_تيرمينال_UI_تيرمينال_UI_RICH_SHOW_EDGE": "volmemlyzer.terminalUI.TerminalUI.RICH_SHOW_EDGE",
    "فولميمليزير_تيرمينال_UI_تيرمينال_UI_RICH_SHOW_LINES": "volmemlyzer.terminalUI.TerminalUI.RICH_SHOW_LINES",
    "فولميمليزير_تيرمينال_UI_تيرمينال_UI_اكسينت_CHAR": "volmemlyzer.terminalUI.TerminalUI.ACCENT_CHAR",
    "فولميمليزير_تيرمينال_UI_تيرمينال_UI_سافيتي_مارجين": "volmemlyzer.terminalUI.TerminalUI.SAFETY_MARGIN",
}

IMPORT_MODULES = ['volmemlyzer', 'volmemlyzer.analysis', 'volmemlyzer.cli', 'volmemlyzer.converters', 'volmemlyzer.core', 'volmemlyzer.extractor_registry', 'volmemlyzer.extractors', 'volmemlyzer.pipeline', 'volmemlyzer.plugins', 'volmemlyzer.runner', 'volmemlyzer.terminalUI', 'volmemlyzer.utilities']
IMPORT_CHECK = r"(?<![\w.])(?:volmemlyzer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VOLMEMLYZER_HELP = [
    "# volmemlyzer - مكتبة volmemlyzer للغة APL",
]

_VOLMEMLYZER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _volmemlyzer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VOLMEMLYZER_CONSTS:
        return VOLMEMLYZER_CONSTS[word]
    if word in VOLMEMLYZER_FUNCS:
        return VOLMEMLYZER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VOLMEMLYZER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VOLMEMLYZER_TOKEN.sub(_volmemlyzer_replace, text)
