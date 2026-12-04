"""مولّد تلقائياً — مكتبة bashkit لـ APL.

مكتبة bashkit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bashkit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BASHKIT_FUNCS = {
    "باشكيت_باش_خطأ": "bashkit.BashError",
    "باشكيت_باكيد_كوميت": "bashkit.PackedCommit",
    "باشكيت_باكيد_كوميت_إلى_بايتات": "bashkit.PackedCommit.to_bytes",
    "باشكيت_بيدانتيك_ي_إنشاء_باش_تول": "bashkit.pydantic_ai.create_bash_tool",
    "باشكيت_تيرمينال": "bashkit.Terminal",
    "باشكيت_تيرمينال_استدعاء": "bashkit.Terminal.call",
    "باشكيت_تيرمينال_اكتيفيتي": "bashkit.Terminal.activity",
    "باشكيت_تيرمينال_تول_ديفينيتيون": "bashkit.Terminal.tool_definition",
    "باشكيت_تيرمينال_حجم": "bashkit.Terminal.size",
    "باشكيت_تيرمينال_خذ_اوتبوت": "bashkit.Terminal.take_output",
    "باشكيت_تيرمينال_خذ_ترانسكريبت": "bashkit.Terminal.take_transcript",
    "باشكيت_تيرمينال_ريسيز": "bashkit.Terminal.resize",
    "باشكيت_تيرمينال_سكرين_نص": "bashkit.Terminal.screen_text",
    "باشكيت_تيرمينال_سيستيم_برومبت": "bashkit.Terminal.system_prompt",
    "باشكيت_تيرمينال_سيند": "bashkit.Terminal.send",
    "باشكيت_تيرمينال_شغّل_ونتيل_يدل": "bashkit.Terminal.run_until_idle",
    "باشكيت_تيرمينال_فس": "bashkit.Terminal.fs",
    "باشكيت_تيرمينال_كورسور": "bashkit.Terminal.cursor",
    "باشكيت_تيرمينال_هل_التيرنات_سكرين": "bashkit.Terminal.is_alternate_screen",
    "باشكيت_تيرمينال_هيستوري_نص": "bashkit.Terminal.history_text",
    "باشكيت_تيرمينال_ينبوت_برومبت": "bashkit.Terminal.input_prompt",
    "باشكيت_ديباجينتس_إنشاء_باش_ميدليوار": "bashkit.deepagents.create_bash_middleware",
    "باشكيت_ديباجينتس_إنشاء_باشكيت_باكيند": "bashkit.deepagents.create_bashkit_backend",
    "باشكيت_سنابشوت_جراف": "bashkit.SnapshotGraph",
    "باشكيت_سنابشوت_جراف_انسيستري": "bashkit.SnapshotGraph.ancestry",
    "باشكيت_سنابشوت_جراف_بارينتس": "bashkit.SnapshotGraph.parents",
    "باشكيت_سنابشوت_جراف_بلان_تشيكاوت": "bashkit.SnapshotGraph.plan_checkout",
    "باشكيت_سنابشوت_جراف_ديف": "bashkit.SnapshotGraph.diff",
    "باشكيت_سنابشوت_جراف_ريتشابل": "bashkit.SnapshotGraph.reachable",
    "باشكيت_سنابشوت_جراف_كابابيليتيس": "bashkit.SnapshotGraph.capabilities",
    "باشكيت_سنابشوت_جراف_ميتا": "bashkit.SnapshotGraph.meta",
    "باشكيت_سنابشوت_ديف": "bashkit.SnapshotDiff",
    "باشكيت_سنابشوت_ديف_هل_يمبتي": "bashkit.SnapshotDiff.is_empty",
    "باشكيت_كابابيليتي_فينجيربرينت": "bashkit.CapabilityFingerprint",
    "باشكيت_كوماند_اوتبوت": "bashkit.CommandOutput",
    "باشكيت_كوماند_اوتبوت_اكتب": "bashkit.CommandOutput.write",
    "باشكيت_كوماند_ستاتوس": "bashkit.CommandStatus",
    "باشكيت_كوماند_كونتيكست": "bashkit.CommandContext",
    "باشكيت_كوماند_ينبوت": "bashkit.CommandInput",
    "باشكيت_كوماند_ينبوت_اقرأ_مقطع": "bashkit.CommandInput.read_chunk",
    "باشكيت_لانجتشين_إنشاء_باش_تول": "bashkit.langchain.create_bash_tool",
    "باشكيت_لانجتشين_إنشاء_سكريبتيد_تول": "bashkit.langchain.create_scripted_tool",
    "باشكيت_لانجتشين_باش_تول_ينبوت": "bashkit.langchain.BashToolInput",
    "باشكيت_لانجتشين_باشكيت_تول": "bashkit.langchain.BashkitTool",
    "باشكيت_لانجتشين_باشكيت_تول_موديل_بوست_ينيت": "bashkit.langchain.BashkitTool.model_post_init",
    "باشكيت_لانجتشين_سكريبتيد_تول_لانج_سلسلة": "bashkit.langchain.ScriptedToolLangChain",
    "باشكيت_لانجتشين_سكريبتيد_تول_لانج_سلسلة_موديل_بوست_ينيت": "bashkit.langchain.ScriptedToolLangChain.model_post_init",
}

BASHKIT_CONSTS = {
    "باشكيت_بيدانتيك_ي_بيدانتيك_AI_افيلابل": "bashkit.pydantic_ai.PYDANTIC_AI_AVAILABLE",
    "باشكيت_ديباجينتس_TYPE_تشيكينج": "bashkit.deepagents.TYPE_CHECKING",
    "باشكيت_ديباجينتس_ديباجينتس_افيلابل": "bashkit.deepagents.DEEPAGENTS_AVAILABLE",
    "باشكيت_لانجتشين_TYPE_تشيكينج": "bashkit.langchain.TYPE_CHECKING",
    "باشكيت_لانجتشين_لانجتشين_افيلابل": "bashkit.langchain.LANGCHAIN_AVAILABLE",
}

IMPORT_MODULES = ['bashkit', 'bashkit.deepagents', 'bashkit.langchain', 'bashkit.pydantic_ai']
IMPORT_CHECK = r"(?<![\w.])(?:bashkit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BASHKIT_HELP = [
    "# bashkit - مكتبة bashkit للغة APL",
]

_BASHKIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bashkit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BASHKIT_CONSTS:
        return BASHKIT_CONSTS[word]
    if word in BASHKIT_FUNCS:
        return BASHKIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BASHKIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BASHKIT_TOKEN.sub(_bashkit_replace, text)
