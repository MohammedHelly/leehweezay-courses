# L07 (Part 1) · OOP in Python: the Data Inside the Class

<div dir="rtl" align="right">

## الداتا جوّه الـ class… مين يقدر يغيّرها؟ وإزاي نحميها؟

**الفكرة:** الـ **constructor** (واسمه `__init__` في Python) بيجهّز الـ object أول ما يتعمل. الـ **access level** بيحدّد مين يوصل للداتا: في C# الـ `private` قفل بجد، أما Python مافيهاش قفل. الـ underscore الواحد اتفاق (ده داخلي)، والاتنين underscore بيغيّروا الاسم (**name mangling**) فيقلّ الغلط بالصدفة، بس الداتا لسه ممكن توصلها. الحماية في Python بالاتفاق: نتعامل مع الداتا بالـ methods.

</div>

**Idea:** the **constructor** (`__init__` in Python) sets up an object when it is created. The **access level** decides who can reach the data: in C#, `private` is a real lock; Python has no lock. One underscore is an agreement (this is internal), and two underscores change the name (**name mangling**), which makes accidents less likely, but the data can still be reached. In Python the protection is an agreement: we use the data through the methods.

## Files

| File | What it shows | <div dir="rtl" align="right">‏بيورّي إيه‏</div> |
|---|---|---|
| [account.py](account.py) | A first class: constructor, attribute, methods | <div dir="rtl" align="right">‏أول class: الـ constructor والـ attribute والـ methods‏</div> |
| [constructor.py](constructor.py) | When the constructor runs | <div dir="rtl" align="right">‏الـ constructor بيشتغل إمتى‏</div> |
| [access-levels-csharp/Program.cs](access-levels-csharp/Program.cs) | public, protected and private in C# | <div dir="rtl" align="right">‏مستويات الوصول في C#‏</div> |
| [shop_one_underscore.py](shop_one_underscore.py) | The branch with `_sugar_kg`, changed from outside | <div dir="rtl" align="right">‏الفرع بـ underscore واحد، والتغيير من برّه‏</div> |
| [shop_two_underscores.py](shop_two_underscores.py) | The branch with `__sugar_kg`, and the changed name | <div dir="rtl" align="right">‏الفرع باتنين underscore، والاسم الجديد‏</div> |
| [mangling.py](mangling.py) | Why the name changes: a child class with the same name | <div dir="rtl" align="right">‏ليه الاسم بيتغيّر: class بتورث وعندها نفس الاسم‏</div> |
| [handout/L07a_handout.pdf](handout/L07a_handout.pdf) | Lesson handout (Arabic + English) | <div dir="rtl" align="right">‏ملخص الدرس PDF (عربي + إنجليزي)‏</div> |
| [solution/account.py](solution/account.py) | Exercise solution | <div dir="rtl" align="right">‏حل التمرين‏</div> |

Every Python `.output.txt` is the real output of the file with the same name: `python account.py` (Python 3.13). C#: run `dotnet new console -n Bank` (.NET 10), replace its `Program.cs` with this one, and run `dotnet build`. Then change `public` on the `balance` line to `protected`, then `private`, and build each time: `protected.output.txt` and `private.output.txt` are the real build output.

## Exercise

Give `balance` in `account.py` two underscores, and add a method called `withdraw` that refuses if the amount is more than the balance. Then try it: an account with 100, withdraw 30, then withdraw 500, and print the balance. Try first, then compare with [solution/account.py](solution/account.py).

<div dir="rtl" align="right">‏خلّي balance في account.py باتنين underscore، وضيف method اسمها withdraw للسحب، ترفض لو المبلغ أكبر من الرصيد. وبعدها جرّب: حساب بـ 100، اسحب 30، وبعدين اسحب 500، واطبع الرصيد. حاول الأول، وبعدين قارن بـ <a href="solution/account.py">solution/account.py</a>.‏</div>

## Quiz (answer at the start of the next lesson)

`balance` inside `Account` has two underscores, and outside code prints it by the same name. Does it print 100, or raise an `AttributeError` (Python can't find that name)? Answer in the video comments first.

<div dir="rtl" align="right">‏سؤال الدرس (الإجابة في أول الدرس الجاي): لو balance جوّه Account باتنين underscore، والكود اللي برّه طبعه بنفس الاسم: هيطبع مية، ولا هيطلع AttributeError، يعني Python مش لاقي الاسم ده؟ اكتب إجابتك في التعليقات الأول.‏</div>

Lesson 7 (Part 1) · FILE VERSION 2 · 2026-12-24
