# L06 · Exercise solution · حل التمرين

<div dir="rtl" align="right">

**القاعدة من الدرس:** «ده نوع من ده» = inheritance. «عنده» والجزء بيتشال مع صاحبه = composition. «عنده» والجزء يقدر يعيش من غيره = aggregation.

| الزوج | الإجابة |
|---|---|
| الأتوبيس والعربية | نوع من (inheritance): «الأتوبيس نوع من العربيات»، و<code>Bus</code> بيورث من <code>Vehicle</code>. |
| الكتاب وصفحاته | composition: الصفحات جزء من الكتاب ده بس… ولو الكتاب اتشال، صفحاته بتتشال معاه. |
| المكتبة وكتبها | aggregation: الكتاب يقدر يتنقل لمكتبة تانية… عمره مش مربوط بعمر المكتبة. |
| الطلب وأصنافه | composition: «أصنافه» هنا سطور الطلب (الصنف والكمية)… تابعة للطلب ده بس، ولو الطلب اتلغى بتتشال معاه. |

**الإجابة بتعتمد على البرنامج محتاج إيه:** لو قلت إجابة تانية وعندك سبب من احتياج البرنامج، إجابتك صح.

</div>

**The lesson's rule:** "is a kind of" = inheritance. "Has" and the part goes with its owner = composition. "Has" and the part can live without it = aggregation.

| Pair | Answer |
|---|---|
| The bus and the vehicle | "Is a kind of" (inheritance): a bus is a vehicle; `Bus` inherits from `Vehicle`. |
| A book and its pages | Composition: the pages belong to this book only; remove the book and its pages go with it. |
| A library and its books | Aggregation: a book can move to another library; its lifetime is not tied to the library's. |
| An order and its items | Composition: the items are the order's lines (item and quantity); they belong to this order only and go when it is cancelled. |

**The answer depends on what the program needs:** if you gave another answer with a reason from the program's needs, it is correct.

Lesson 6 · FILE VERSION 1 · 2026-12-14
