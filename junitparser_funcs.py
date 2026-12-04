"""مولّد تلقائياً — مكتبة junitparser لـ APL.

مكتبة junitparser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية junitparser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JUNITPARSER_FUNCS = {
    "جونيتبارسير_جونيتبارسير_J_ونيت_كسمل": "junitparser.junitparser.JUnitXml",
    "جونيتبارسير_جونيتبارسير_J_ونيت_كسمل_أضف_تيستسويت": "junitparser.junitparser.JUnitXml.add_testsuite",
    "جونيتبارسير_جونيتبارسير_J_ونيت_كسمل_اكتب": "junitparser.junitparser.JUnitXml.write",
    "جونيتبارسير_جونيتبارسير_J_ونيت_كسمل_حدّث_إحصاءات": "junitparser.junitparser.JUnitXml.update_statistics",
    "جونيتبارسير_جونيتبارسير_J_ونيت_كسمل_خطأ": "junitparser.junitparser.JUnitXmlError",
    "جونيتبارسير_جونيتبارسير_J_ونيت_كسمل_فرومروت": "junitparser.junitparser.JUnitXml.fromroot",
    "جونيتبارسير_جونيتبارسير_J_ونيت_كسمل_فرومسترينج": "junitparser.junitparser.JUnitXml.fromstring",
    "جونيتبارسير_جونيتبارسير_J_ونيت_كسمل_فرومفيل": "junitparser.junitparser.JUnitXml.fromfile",
    "جونيتبارسير_جونيتبارسير_اتر": "junitparser.junitparser.Attr",
    "جونيتبارسير_جونيتبارسير_اتريبوتيد": "junitparser.junitparser.attributed",
    "جونيتبارسير_جونيتبارسير_اكتب_كسمل": "junitparser.junitparser.write_xml",
    "جونيتبارسير_جونيتبارسير_بروبيرتي": "junitparser.junitparser.Property",
    "جونيتبارسير_جونيتبارسير_بروبيرتيس": "junitparser.junitparser.Properties",
    "جونيتبارسير_جونيتبارسير_بروبيرتيس_أضف_بروبيرتي": "junitparser.junitparser.Properties.add_property",
    "جونيتبارسير_جونيتبارسير_تيست_سويت": "junitparser.junitparser.TestSuite",
    "جونيتبارسير_جونيتبارسير_تيست_سويت_أضف_بروبيرتي": "junitparser.junitparser.TestSuite.add_property",
    "جونيتبارسير_جونيتبارسير_تيست_سويت_أضف_تيستسويت": "junitparser.junitparser.TestSuite.add_testsuite",
    "جونيتبارسير_جونيتبارسير_تيست_سويت_أضف_تيستكاس": "junitparser.junitparser.TestSuite.add_testcase",
    "جونيتبارسير_جونيتبارسير_تيست_سويت_أضف_تيستكاسيس": "junitparser.junitparser.TestSuite.add_testcases",
    "جونيتبارسير_جونيتبارسير_تيست_سويت_احذف_بروبيرتي": "junitparser.junitparser.TestSuite.remove_property",
    "جونيتبارسير_جونيتبارسير_تيست_سويت_احذف_تيستكاس": "junitparser.junitparser.TestSuite.remove_testcase",
    "جونيتبارسير_جونيتبارسير_تيست_سويت_اكتب": "junitparser.junitparser.TestSuite.write",
    "جونيتبارسير_جونيتبارسير_تيست_سويت_بروبيرتيس": "junitparser.junitparser.TestSuite.properties",
    "جونيتبارسير_جونيتبارسير_تيست_سويت_تيستسويتيس": "junitparser.junitparser.TestSuite.testsuites",
    "جونيتبارسير_جونيتبارسير_تيست_سويت_حدّث_إحصاءات": "junitparser.junitparser.TestSuite.update_statistics",
    "جونيتبارسير_جونيتبارسير_تيست_كاس": "junitparser.junitparser.TestCase",
    "جونيتبارسير_جونيتبارسير_جونيتكسمل": "junitparser.junitparser.junitxml",
    "جونيتبارسير_جونيتبارسير_خطأ": "junitparser.junitparser.Error",
    "جونيتبارسير_جونيتبارسير_سكيبيد": "junitparser.junitparser.Skipped",
    "جونيتبارسير_جونيتبارسير_سيستيم": "junitparser.junitparser.System",
    "جونيتبارسير_جونيتبارسير_سيستيم_اوت": "junitparser.junitparser.SystemOut",
    "جونيتبارسير_جونيتبارسير_سيستيم_ير": "junitparser.junitparser.SystemErr",
    "جونيتبارسير_جونيتبارسير_صحيح_اتر": "junitparser.junitparser.IntAttr",
    "جونيتبارسير_جونيتبارسير_عشري_اتر": "junitparser.junitparser.FloatAttr",
    "جونيتبارسير_جونيتبارسير_فيلور": "junitparser.junitparser.Failure",
    "جونيتبارسير_جونيتبارسير_فينال_نتيجة": "junitparser.junitparser.FinalResult",
    "جونيتبارسير_جونيتبارسير_نتيجة": "junitparser.junitparser.Result",
    "جونيتبارسير_جونيتبارسير_يليمينت": "junitparser.junitparser.Element",
    "جونيتبارسير_جونيتبارسير_يليمينت_ألحق": "junitparser.junitparser.Element.append",
    "جونيتبارسير_جونيتبارسير_يليمينت_احذف": "junitparser.junitparser.Element.remove",
    "جونيتبارسير_جونيتبارسير_يليمينت_تشيلد": "junitparser.junitparser.Element.child",
    "جونيتبارسير_جونيتبارسير_يليمينت_توسترينج": "junitparser.junitparser.Element.tostring",
    "جونيتبارسير_جونيتبارسير_يليمينت_فرومسترينج": "junitparser.junitparser.Element.fromstring",
    "جونيتبارسير_جونيتبارسير_يليمينت_فروميليم": "junitparser.junitparser.Element.fromelem",
    "جونيتبارسير_جونيتبارسير_يليمينت_مدّد": "junitparser.junitparser.Element.extend",
    "جونيتبارسير_جونيتبارسير_يليمينت_يتيرتشيلدرين": "junitparser.junitparser.Element.iterchildren",
    "جونيتبارسير_كسونيت_2_J_ونيت_كسمل": "junitparser.xunit2.JUnitXml",
    "جونيتبارسير_كسونيت_2_J_ونيت_كسمل_حدّث_إحصاءات": "junitparser.xunit2.JUnitXml.update_statistics",
    "جونيتبارسير_كسونيت_2_تيست_سويت": "junitparser.xunit2.TestSuite",
    "جونيتبارسير_كسونيت_2_تيست_كاس": "junitparser.xunit2.TestCase",
    "جونيتبارسير_كسونيت_2_تيست_كاس_أضف_بروبيرتي": "junitparser.xunit2.TestCase.add_property",
    "جونيتبارسير_كسونيت_2_تيست_كاس_أضف_ينتيريم_نتيجة": "junitparser.xunit2.TestCase.add_interim_result",
    "جونيتبارسير_كسونيت_2_تيست_كاس_احذف_بروبيرتي": "junitparser.xunit2.TestCase.remove_property",
    "جونيتبارسير_كسونيت_2_تيست_كاس_بروبيرتيس": "junitparser.xunit2.TestCase.properties",
    "جونيتبارسير_كسونيت_2_تيست_كاس_ريرون_فيلوريس": "junitparser.xunit2.TestCase.rerun_failures",
    "جونيتبارسير_كسونيت_2_تيست_كاس_ريرون_يرورس": "junitparser.xunit2.TestCase.rerun_errors",
    "جونيتبارسير_كسونيت_2_تيست_كاس_فلاكي_فيلوريس": "junitparser.xunit2.TestCase.flaky_failures",
    "جونيتبارسير_كسونيت_2_تيست_كاس_فلاكي_يرورس": "junitparser.xunit2.TestCase.flaky_errors",
    "جونيتبارسير_كسونيت_2_ريرون_خطأ": "junitparser.xunit2.RerunError",
    "جونيتبارسير_كسونيت_2_ريرون_فيلور": "junitparser.xunit2.RerunFailure",
    "جونيتبارسير_كسونيت_2_ستاك_تراك": "junitparser.xunit2.StackTrace",
    "جونيتبارسير_كسونيت_2_فلاكي_خطأ": "junitparser.xunit2.FlakyError",
    "جونيتبارسير_كسونيت_2_فلاكي_فيلور": "junitparser.xunit2.FlakyFailure",
    "جونيتبارسير_كسونيت_2_ينتيريم_نتيجة": "junitparser.xunit2.InterimResult",
    "جونيتبارسير_كلي_فيريفي": "junitparser.cli.verify",
    "جونيتبارسير_كلي_ميرج": "junitparser.cli.merge",
    "جونيتبارسير_كلي_مين": "junitparser.cli.main",
}

JUNITPARSER_CONSTS = {
}

IMPORT_MODULES = ['junitparser', 'junitparser.cli', 'junitparser.junitparser', 'junitparser.xunit2']
IMPORT_CHECK = r"(?<![\w.])(?:junitparser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JUNITPARSER_HELP = [
    "# junitparser - مكتبة junitparser للغة APL",
]

_JUNITPARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _junitparser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JUNITPARSER_CONSTS:
        return JUNITPARSER_CONSTS[word]
    if word in JUNITPARSER_FUNCS:
        return JUNITPARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JUNITPARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JUNITPARSER_TOKEN.sub(_junitparser_replace, text)
