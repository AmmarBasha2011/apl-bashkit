# مكتبة bashkit للغة APL

مكتبة bashkit للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bashkit`.

## التثبيت

```
عمار مكتبة تحميل bashkit
```

أو من داخل مشروعك:

```apl
استورد bashkit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bashkit`، فلازم تكون متسطبة:

```
pip install bashkit
```

## الكلمات اللي بتضيفها

**52 عنصراً عربياً** (الدوال: 47، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باشكيت_باش_خطأ` | `bashkit.BashError` | دالة |
| `باشكيت_باكيد_كوميت` | `bashkit.PackedCommit` | دالة |
| `باشكيت_باكيد_كوميت_إلى_بايتات` | `bashkit.PackedCommit.to_bytes` | دالة |
| `باشكيت_بيدانتيك_ي_إنشاء_باش_تول` | `bashkit.pydantic_ai.create_bash_tool` | دالة |
| `باشكيت_تيرمينال` | `bashkit.Terminal` | دالة |
| `باشكيت_تيرمينال_استدعاء` | `bashkit.Terminal.call` | دالة |
| `باشكيت_تيرمينال_اكتيفيتي` | `bashkit.Terminal.activity` | دالة |
| `باشكيت_تيرمينال_تول_ديفينيتيون` | `bashkit.Terminal.tool_definition` | دالة |
| `باشكيت_تيرمينال_حجم` | `bashkit.Terminal.size` | دالة |
| `باشكيت_تيرمينال_خذ_اوتبوت` | `bashkit.Terminal.take_output` | دالة |
| `باشكيت_تيرمينال_خذ_ترانسكريبت` | `bashkit.Terminal.take_transcript` | دالة |
| `باشكيت_تيرمينال_ريسيز` | `bashkit.Terminal.resize` | دالة |
| `باشكيت_تيرمينال_سكرين_نص` | `bashkit.Terminal.screen_text` | دالة |
| `باشكيت_تيرمينال_سيستيم_برومبت` | `bashkit.Terminal.system_prompt` | دالة |
| `باشكيت_تيرمينال_سيند` | `bashkit.Terminal.send` | دالة |
| `باشكيت_تيرمينال_شغّل_ونتيل_يدل` | `bashkit.Terminal.run_until_idle` | دالة |
| `باشكيت_تيرمينال_فس` | `bashkit.Terminal.fs` | دالة |
| `باشكيت_تيرمينال_كورسور` | `bashkit.Terminal.cursor` | دالة |
| `باشكيت_تيرمينال_هل_التيرنات_سكرين` | `bashkit.Terminal.is_alternate_screen` | دالة |
| `باشكيت_تيرمينال_هيستوري_نص` | `bashkit.Terminal.history_text` | دالة |
| `باشكيت_تيرمينال_ينبوت_برومبت` | `bashkit.Terminal.input_prompt` | دالة |
| `باشكيت_ديباجينتس_إنشاء_باش_ميدليوار` | `bashkit.deepagents.create_bash_middleware` | دالة |
| `باشكيت_ديباجينتس_إنشاء_باشكيت_باكيند` | `bashkit.deepagents.create_bashkit_backend` | دالة |
| `باشكيت_سنابشوت_جراف` | `bashkit.SnapshotGraph` | دالة |
| `باشكيت_سنابشوت_جراف_انسيستري` | `bashkit.SnapshotGraph.ancestry` | دالة |
| `باشكيت_سنابشوت_جراف_بارينتس` | `bashkit.SnapshotGraph.parents` | دالة |
| `باشكيت_سنابشوت_جراف_بلان_تشيكاوت` | `bashkit.SnapshotGraph.plan_checkout` | دالة |
| `باشكيت_سنابشوت_جراف_ديف` | `bashkit.SnapshotGraph.diff` | دالة |
| `باشكيت_سنابشوت_جراف_ريتشابل` | `bashkit.SnapshotGraph.reachable` | دالة |
| `باشكيت_سنابشوت_جراف_كابابيليتيس` | `bashkit.SnapshotGraph.capabilities` | دالة |
| `باشكيت_سنابشوت_جراف_ميتا` | `bashkit.SnapshotGraph.meta` | دالة |
| `باشكيت_سنابشوت_ديف` | `bashkit.SnapshotDiff` | دالة |
| `باشكيت_سنابشوت_ديف_هل_يمبتي` | `bashkit.SnapshotDiff.is_empty` | دالة |
| `باشكيت_كابابيليتي_فينجيربرينت` | `bashkit.CapabilityFingerprint` | دالة |
| `باشكيت_كوماند_اوتبوت` | `bashkit.CommandOutput` | دالة |
| `باشكيت_كوماند_اوتبوت_اكتب` | `bashkit.CommandOutput.write` | دالة |
| `باشكيت_كوماند_ستاتوس` | `bashkit.CommandStatus` | دالة |
| `باشكيت_كوماند_كونتيكست` | `bashkit.CommandContext` | دالة |
| `باشكيت_كوماند_ينبوت` | `bashkit.CommandInput` | دالة |
| `باشكيت_كوماند_ينبوت_اقرأ_مقطع` | `bashkit.CommandInput.read_chunk` | دالة |
| `باشكيت_لانجتشين_إنشاء_باش_تول` | `bashkit.langchain.create_bash_tool` | دالة |
| `باشكيت_لانجتشين_إنشاء_سكريبتيد_تول` | `bashkit.langchain.create_scripted_tool` | دالة |
| `باشكيت_لانجتشين_باش_تول_ينبوت` | `bashkit.langchain.BashToolInput` | دالة |
| `باشكيت_لانجتشين_باشكيت_تول` | `bashkit.langchain.BashkitTool` | دالة |
| `باشكيت_لانجتشين_باشكيت_تول_موديل_بوست_ينيت` | `bashkit.langchain.BashkitTool.model_post_init` | دالة |
| `باشكيت_لانجتشين_سكريبتيد_تول_لانج_سلسلة` | `bashkit.langchain.ScriptedToolLangChain` | دالة |
| `باشكيت_لانجتشين_سكريبتيد_تول_لانج_سلسلة_موديل_بوست_ينيت` | `bashkit.langchain.ScriptedToolLangChain.model_post_init` | دالة |
| `باشكيت_بيدانتيك_ي_بيدانتيك_AI_افيلابل` | `bashkit.pydantic_ai.PYDANTIC_AI_AVAILABLE` | ثابت |
| `باشكيت_ديباجينتس_TYPE_تشيكينج` | `bashkit.deepagents.TYPE_CHECKING` | ثابت |
| `باشكيت_ديباجينتس_ديباجينتس_افيلابل` | `bashkit.deepagents.DEEPAGENTS_AVAILABLE` | ثابت |
| `باشكيت_لانجتشين_TYPE_تشيكينج` | `bashkit.langchain.TYPE_CHECKING` | ثابت |
| `باشكيت_لانجتشين_لانجتشين_افيلابل` | `bashkit.langchain.LANGCHAIN_AVAILABLE` | ثابت |
