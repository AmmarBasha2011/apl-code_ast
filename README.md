Last updated: 2026-12-08

# مكتبة code_ast للغة APL

مكتبة code_ast للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `code_ast`.

## التثبيت

```
عمار مكتبة تحميل code_ast
```

أو من داخل مشروعك:

```apl
استورد code_ast
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `code_ast`، فلازم تكون متسطبة:

```
pip install code_ast
```

## الكلمات اللي بتضيفها

**45 عنصراً عربياً** (الدوال: 45، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كود_است_إعداد_بارسير_إعداد` | `code_ast.config.ParserConfig` | دالة |
| `كود_است_إعداد_بارسير_إعداد_حدّث` | `code_ast.config.ParserConfig.update` | دالة |
| `كود_است_است` | `code_ast.ast` | دالة |
| `كود_است_بارسيرس_AST_بارسير` | `code_ast.parsers.ASTParser` | دالة |
| `كود_است_بارسيرس_AST_بارسير_بارس` | `code_ast.parsers.ASTParser.parse` | دالة |
| `كود_است_بارسيرس_AST_بارسير_بارس_بايتات` | `code_ast.parsers.ASTParser.parse_bytes` | دالة |
| `كود_است_بارسيرس_حمّل_لانجواج` | `code_ast.parsers.load_language` | دالة |
| `كود_است_بارسيرس_طابق_سبان` | `code_ast.parsers.match_span` | دالة |
| `كود_است_ترانسفورمير_AST_ترانسفورمير` | `code_ast.transformer.ASTTransformer` | دالة |
| `كود_است_ترانسفورمير_AST_ترانسفورمير_عند_ليف` | `code_ast.transformer.ASTTransformer.on_leave` | دالة |
| `كود_است_ترانسفورمير_AST_ترانسفورمير_فروم_كود_أسطر` | `code_ast.transformer.ASTTransformer.from_code_lines` | دالة |
| `كود_است_ترانسفورمير_AST_ترانسفورمير_كود` | `code_ast.transformer.ASTTransformer.code` | دالة |
| `كود_است_ترانسفورمير_AST_ترانسفورمير_يديت` | `code_ast.transformer.ASTTransformer.edit` | دالة |
| `كود_است_ترانسفورمير_تري_حدّث` | `code_ast.transformer.TreeUpdate` | دالة |
| `كود_است_ترانسفورمير_تري_حدّث_كومبيل` | `code_ast.transformer.TreeUpdate.compile` | دالة |
| `كود_است_ترانسفورمير_سوبتري_حدّث` | `code_ast.transformer.SubtreeUpdate` | دالة |
| `كود_است_ترانسفورمير_فورماتيد_حدّث` | `code_ast.transformer.FormattedUpdate` | دالة |
| `كود_است_ترانسفورمير_فورماتيد_حدّث_كومبيل` | `code_ast.transformer.FormattedUpdate.compile` | دالة |
| `كود_است_ترانسفورمير_نص_حدّث` | `code_ast.transformer.TextUpdate` | دالة |
| `كود_است_ترانسفورمير_نص_حدّث_كومبيل` | `code_ast.transformer.TextUpdate.compile` | دالة |
| `كود_است_ترانسفورمير_نود_حدّث` | `code_ast.transformer.NodeUpdate` | دالة |
| `كود_است_ترانسفورمير_نود_حدّث_كومبيل` | `code_ast.transformer.NodeUpdate.compile` | دالة |
| `كود_است_ترانسفورمير_يديت_تري` | `code_ast.transformer.EditTree` | دالة |
| `كود_است_ترانسفورمير_يديت_تري_ابلي` | `code_ast.transformer.EditTree.apply` | دالة |
| `كود_است_ترانسفورمير_يديت_حدّث` | `code_ast.transformer.EditUpdate` | دالة |
| `كود_است_ترانسفورمير_يديت_حدّث_كومبيل` | `code_ast.transformer.EditUpdate.compile` | دالة |
| `كود_است_ترانسفورمير_يديت_يكسيكوتور` | `code_ast.transformer.EditExecutor` | دالة |
| `كود_است_ترانسفورمير_يديت_يكسيكوتور_والك` | `code_ast.transformer.EditExecutor.walk` | دالة |
| `كود_است_تشيك_تري_فور_يرورس` | `code_ast.check_tree_for_errors` | دالة |
| `كود_است_خطأ_فيسيتور` | `code_ast.ErrorVisitor` | دالة |
| `كود_است_خطأ_فيسيتور_فيسيت_ERROR` | `code_ast.ErrorVisitor.visit_ERROR` | دالة |
| `كود_است_ريس_سينتاكس_خطأ` | `code_ast.raise_syntax_error` | دالة |
| `كود_است_فيسيتور_AST_فيسيتور` | `code_ast.visitor.ASTVisitor` | دالة |
| `كود_است_فيسيتور_AST_فيسيتور_عند_فيسيت` | `code_ast.visitor.ASTVisitor.on_visit` | دالة |
| `كود_است_فيسيتور_AST_فيسيتور_عند_ليف` | `code_ast.visitor.ASTVisitor.on_leave` | دالة |
| `كود_است_فيسيتور_AST_فيسيتور_فيسيت` | `code_ast.visitor.ASTVisitor.visit` | دالة |
| `كود_است_فيسيتور_AST_فيسيتور_ليف` | `code_ast.visitor.ASTVisitor.leave` | دالة |
| `كود_است_فيسيتور_AST_فيسيتور_والك` | `code_ast.visitor.ASTVisitor.walk` | دالة |
| `كود_است_فيسيتور_ريسومينج_فيسيتور_كومبوسيتيون` | `code_ast.visitor.ResumingVisitorComposition` | دالة |
| `كود_است_فيسيتور_ريسومينج_فيسيتور_كومبوسيتيون_عند_فيسيت` | `code_ast.visitor.ResumingVisitorComposition.on_visit` | دالة |
| `كود_است_فيسيتور_ريسومينج_فيسيتور_كومبوسيتيون_عند_ليف` | `code_ast.visitor.ResumingVisitorComposition.on_leave` | دالة |
| `كود_است_فيسيتور_فيسيتور_كومبوسيتيون` | `code_ast.visitor.VisitorComposition` | دالة |
| `كود_است_فيسيتور_فيسيتور_كومبوسيتيون_عند_فيسيت` | `code_ast.visitor.VisitorComposition.on_visit` | دالة |
| `كود_است_فيسيتور_فيسيتور_كومبوسيتيون_عند_ليف` | `code_ast.visitor.VisitorComposition.on_leave` | دالة |
| `كود_است_وارن_سينتاكس_خطأ` | `code_ast.warn_syntax_error` | دالة |
