"""مولّد تلقائياً — مكتبة code_ast لـ APL.

مكتبة code_ast للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية code_ast، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CODE_AST_FUNCS = {
    "كود_است_إعداد_بارسير_إعداد": "code_ast.config.ParserConfig",
    "كود_است_إعداد_بارسير_إعداد_حدّث": "code_ast.config.ParserConfig.update",
    "كود_است_است": "code_ast.ast",
    "كود_است_بارسيرس_AST_بارسير": "code_ast.parsers.ASTParser",
    "كود_است_بارسيرس_AST_بارسير_بارس": "code_ast.parsers.ASTParser.parse",
    "كود_است_بارسيرس_AST_بارسير_بارس_بايتات": "code_ast.parsers.ASTParser.parse_bytes",
    "كود_است_بارسيرس_حمّل_لانجواج": "code_ast.parsers.load_language",
    "كود_است_بارسيرس_طابق_سبان": "code_ast.parsers.match_span",
    "كود_است_ترانسفورمير_AST_ترانسفورمير": "code_ast.transformer.ASTTransformer",
    "كود_است_ترانسفورمير_AST_ترانسفورمير_عند_ليف": "code_ast.transformer.ASTTransformer.on_leave",
    "كود_است_ترانسفورمير_AST_ترانسفورمير_فروم_كود_أسطر": "code_ast.transformer.ASTTransformer.from_code_lines",
    "كود_است_ترانسفورمير_AST_ترانسفورمير_كود": "code_ast.transformer.ASTTransformer.code",
    "كود_است_ترانسفورمير_AST_ترانسفورمير_يديت": "code_ast.transformer.ASTTransformer.edit",
    "كود_است_ترانسفورمير_تري_حدّث": "code_ast.transformer.TreeUpdate",
    "كود_است_ترانسفورمير_تري_حدّث_كومبيل": "code_ast.transformer.TreeUpdate.compile",
    "كود_است_ترانسفورمير_سوبتري_حدّث": "code_ast.transformer.SubtreeUpdate",
    "كود_است_ترانسفورمير_فورماتيد_حدّث": "code_ast.transformer.FormattedUpdate",
    "كود_است_ترانسفورمير_فورماتيد_حدّث_كومبيل": "code_ast.transformer.FormattedUpdate.compile",
    "كود_است_ترانسفورمير_نص_حدّث": "code_ast.transformer.TextUpdate",
    "كود_است_ترانسفورمير_نص_حدّث_كومبيل": "code_ast.transformer.TextUpdate.compile",
    "كود_است_ترانسفورمير_نود_حدّث": "code_ast.transformer.NodeUpdate",
    "كود_است_ترانسفورمير_نود_حدّث_كومبيل": "code_ast.transformer.NodeUpdate.compile",
    "كود_است_ترانسفورمير_يديت_تري": "code_ast.transformer.EditTree",
    "كود_است_ترانسفورمير_يديت_تري_ابلي": "code_ast.transformer.EditTree.apply",
    "كود_است_ترانسفورمير_يديت_حدّث": "code_ast.transformer.EditUpdate",
    "كود_است_ترانسفورمير_يديت_حدّث_كومبيل": "code_ast.transformer.EditUpdate.compile",
    "كود_است_ترانسفورمير_يديت_يكسيكوتور": "code_ast.transformer.EditExecutor",
    "كود_است_ترانسفورمير_يديت_يكسيكوتور_والك": "code_ast.transformer.EditExecutor.walk",
    "كود_است_تشيك_تري_فور_يرورس": "code_ast.check_tree_for_errors",
    "كود_است_خطأ_فيسيتور": "code_ast.ErrorVisitor",
    "كود_است_خطأ_فيسيتور_فيسيت_ERROR": "code_ast.ErrorVisitor.visit_ERROR",
    "كود_است_ريس_سينتاكس_خطأ": "code_ast.raise_syntax_error",
    "كود_است_فيسيتور_AST_فيسيتور": "code_ast.visitor.ASTVisitor",
    "كود_است_فيسيتور_AST_فيسيتور_عند_فيسيت": "code_ast.visitor.ASTVisitor.on_visit",
    "كود_است_فيسيتور_AST_فيسيتور_عند_ليف": "code_ast.visitor.ASTVisitor.on_leave",
    "كود_است_فيسيتور_AST_فيسيتور_فيسيت": "code_ast.visitor.ASTVisitor.visit",
    "كود_است_فيسيتور_AST_فيسيتور_ليف": "code_ast.visitor.ASTVisitor.leave",
    "كود_است_فيسيتور_AST_فيسيتور_والك": "code_ast.visitor.ASTVisitor.walk",
    "كود_است_فيسيتور_ريسومينج_فيسيتور_كومبوسيتيون": "code_ast.visitor.ResumingVisitorComposition",
    "كود_است_فيسيتور_ريسومينج_فيسيتور_كومبوسيتيون_عند_فيسيت": "code_ast.visitor.ResumingVisitorComposition.on_visit",
    "كود_است_فيسيتور_ريسومينج_فيسيتور_كومبوسيتيون_عند_ليف": "code_ast.visitor.ResumingVisitorComposition.on_leave",
    "كود_است_فيسيتور_فيسيتور_كومبوسيتيون": "code_ast.visitor.VisitorComposition",
    "كود_است_فيسيتور_فيسيتور_كومبوسيتيون_عند_فيسيت": "code_ast.visitor.VisitorComposition.on_visit",
    "كود_است_فيسيتور_فيسيتور_كومبوسيتيون_عند_ليف": "code_ast.visitor.VisitorComposition.on_leave",
    "كود_است_وارن_سينتاكس_خطأ": "code_ast.warn_syntax_error",
}

CODE_AST_CONSTS = {
}

IMPORT_MODULES = ['code_ast', 'code_ast.ast', 'code_ast.config', 'code_ast.parsers', 'code_ast.transformer', 'code_ast.visitor']
IMPORT_CHECK = r"(?<![\w.])(?:code_ast)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CODE_AST_HELP = [
    "# code_ast - مكتبة code_ast للغة APL",
]

_CODE_AST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _code_ast_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CODE_AST_CONSTS:
        return CODE_AST_CONSTS[word]
    if word in CODE_AST_FUNCS:
        return CODE_AST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CODE_AST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CODE_AST_TOKEN.sub(_code_ast_replace, text)
