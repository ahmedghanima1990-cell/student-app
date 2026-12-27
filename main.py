import os
import flet as ft
import sqlite3

# 1. جلب مسار التخزين الداخلي المسموح به للتطبيق على الهاتف (أو المجلد الحالي "." على الحاسوب)
storage_dir = os.getenv("FLET_APP_STORAGE_DATA", ".")

# 2. دمج المسار مع اسم ملف قاعدة البيانات
db_path = os.path.join(storage_dir, "ahmed.db")

# 3. الاتصال بقاعدة البيانات باستخدام المسار الآمن
conn = sqlite3.connect(db_path, check_same_thread=False)
cursor = conn.cursor()

# باقي كود إنشاء الجدول ودالة main يبقى كما هو بدون أي تغيير...
cursor.execute(""" CREATE TABLE IF NOT EXISTS student(

id INTEGER PRIMARY KEY AUTOINCREMENT,
stname TEXT NOT NULL,
stmail TEXT ,
stphone TEXT NOT NULL,
stadrees TEXT ,
stmath TEXT NOT NULL,
starabic TEXT NOT NULL,
stfranch TEXT NOT NULL,
stenglish TEXT NOT NULL,
stpaint TEXT NOT NULL,
stkymya TEXT NOT NULL)
""")
conn.commit()


def main(page: ft.Page):
    page.title = "حاسبة التاجر البسيطة"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window.width = 450
    page.window.height = 800
    page.padding = 55
    page.scroll = ft.ScrollMode.AUTO

    list_viw = ft.Column(spacing=20)
    show_coubt = ft.Text(size=14, weight="bold", color="white")
    snack = ft.SnackBar(
        duration=5000,
        bgcolor="yellow",
        content=ft.Text("تم اضافة الطالب بنجاح", color="black"),
    )

    def showsna(e):

        page.overlay.append(snack)
        snack.open = True
        page.update()

    cursor.execute("SELECT MAX(id) FROM student")
    result = cursor.fetchone()[0]
    last_id = result if result is not None else 0

    count_text = ft.Text(str(last_id), size=20, weight="bold", color="blue")

    def add(e):

        cursor.execute(
            "INSERT INTO student(stname,stmail,stphone,stadrees,stmath,starabic,stfranch,stenglish,stpaint,stkymya) VALUES (?,?,?,?,?,?,?,?,?,?)",
            (
                txtname.value,
                txtemail.value,
                txtphone.value,
                txtcount.value,
                txtmath.value,
                txtarabic.value,
                txtfranch.value,
                txtenglish.value,
                txtpaint.value,
                txtkymya.value,
            ),
        )

        conn.commit()
        gnerate_id = cursor.lastrowid
        count_text.value = str(gnerate_id)
        page.update()

        showsna(e)

    def show_data(e):
        list_viw.controls.clear()
        cursor.execute("SELECT * FROM student")
        users = cursor.fetchall()
        print(users)

        if users:
            for x in users:
                ma = (
                    int(x[5] or 0)
                    + int(x[6] or 0)
                    + int(x[7] or 0)
                    + int(x[8] or 0)
                    + int(x[9] or 0)
                    + int(x[10] or 0)
                )

                if ma < 50:
                    show_coubt.value = "راسب 😂"
                elif ma > 50:
                    show_coubt.value = "ناجح 😍"

                def delete_student(e, student_id=x[0], student_name=x[1]):
                    # 1. حذف الطالب من قاعدة البيانات باستخدام رقمه
                    cursor.execute("DELETE FROM student WHERE id = ?", (student_id,))
                    conn.commit()

                    # 2. تحديث عداد الطلاب في الأعلى
                    cursor.execute("SELECT MAX(id) FROM student")
                    result=cursor.fetchone()[0]
                    last=result if result is not None else 0
                    count_text.value = str(last)

                    # 3. إظهار رسالة توضح اسم الطالب الذي تم حذفه
                    snack.content = ft.Text(
                        f"تم حذف الطالب: {student_name}", color="black", weight="bold"
                    )
                    snack.bgcolor = "red"
                    page.overlay.append(snack)
                    snack.open = True

                    # 4. إعادة عرض القائمة المحدثة
                    show_data(e)

                list_viw.controls.append(
                    ft.Container(
                        expand=True,
                        border_radius=12,
                        bgcolor="green",
                        padding=15,
                        content=ft.Column(
                            rtl=True,
                            controls=[
                                ft.Row(
                                    controls=[
                                        ft.Icon(ft.Icons.PERSON, color="white"),
                                        ft.Text(
                                            "الاسم :",
                                            color="white",
                                            weight="bold",
                                            size=18,
                                        ),
                                        ft.Text(x[1], color="white"),
                                    ],
                                    wrap=True,
                                ),
                                ft.Row(
                                    controls=[
                                        ft.Icon(ft.Icons.EMAIL, color="white"),
                                        ft.Text(
                                            "عنوان ايميل الطالب :",
                                            color="white",
                                            weight="bold",
                                            size=18,
                                        ),
                                        ft.Text(
                                            x[2], color="white", weight="bold", size=18
                                        ),
                                    ],
                                    wrap=True,
                                ),
                                ft.Row(
                                    controls=[
                                        ft.Icon(ft.Icons.PHONE, color="white"),
                                        ft.Text(
                                            "رقم الموبايل:" + x[3],
                                            color="white",
                                            weight="bold",
                                            size=18,
                                        ),
                                        ft.Text(
                                            "العنوان : " + x[4],
                                            color="white",
                                            weight="bold",
                                            size=18,
                                        ),
                                    ],
                                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                    wrap=True,
                                ),
                                ft.Row(
                                    controls=[
                                        show_coubt,
                                        ft.IconButton(
                                            icon=ft.Icons.DELETE,
                                            icon_color="red",
                                            bgcolor="white",
                                            on_click=delete_student,
                                           
                                        ),
                                    ],
                                ),
                            ],
                        ),
                    )
                )

                page.update()

    txtname = ft.TextField(
        label="اسم الطالب", rtl=True, height=40, prefix_icon=ft.Icons.PERSON
    )
    txtemail = ft.TextField(
        label="البريد الالكتروني", prefix_icon=ft.Icons.EMAIL, rtl=True, height=40
    )
    txtphone = ft.TextField(
        label="رقم الهاتف", prefix_icon=ft.Icons.PHONE, rtl=True, height=40
    )
    txtcount = ft.TextField(
        label="العنوان او السكن",
        prefix_icon=ft.Icons.LOCATION_CITY,
        rtl=True,
        height=40,
    )
    txtmath = ft.TextField(label="رياضيات", width=100, text_align=ft.TextAlign.CENTER)
    txtarabic = ft.TextField(label="عربي", width=100, text_align=ft.TextAlign.CENTER)
    txtfranch = ft.TextField(label="فرنسي", width=100, text_align=ft.TextAlign.CENTER)
    txtenglish = ft.TextField(
        label="انكليزي", width=100, text_align=ft.TextAlign.CENTER
    )
    txtpaint = ft.TextField(label="الرسم", width=100, text_align=ft.TextAlign.CENTER)
    txtkymya = ft.TextField(label="كيمياء", width=100, text_align=ft.TextAlign.CENTER)

    row_image = ft.Row(
        controls=[
            ft.Image(src="office.gif", width=300, height=200),
        ],
        alignment=ft.MainAxisAlignment.CENTER,
    )
    row_tech = ft.Row(
        controls=[
            ft.Text(
                value=" ' تطبيق الطالب والمعلم في جيبك ' ",
                size=20,
                weight="bold",
                text_align=ft.TextAlign.CENTER,
                color="red",
            ),
        ],
        alignment=ft.MainAxisAlignment.CENTER,
    )
    row_cou = ft.Row(
        controls=[
            count_text,
            ft.Text(
                "🤣 :  عدد الطلاب المسجلين  ", size=20, weight="bold", color="black"
            ),
        ],
        alignment=ft.MainAxisAlignment.CENTER,
    )
    rowmate1 = ft.Row(
        controls=[
            txtmath,
            txtarabic,
            txtfranch,
        ],
        alignment=ft.MainAxisAlignment.CENTER,
    )
    rowmate2 = ft.Row(
        controls=[
            txtenglish,
            txtpaint,
            txtkymya,
        ],
        alignment=ft.MainAxisAlignment.CENTER,
    )
    rowbtn = ft.Row(
        controls=[
            ft.Button(
                "عرض كل الطلاب",
                bgcolor="blue",
                color="white",
                icon=ft.Icons.SHOWER,
                on_click=show_data,
            ),
            ft.Button(
                "اضافة طالب جديد ",
                bgcolor="blue",
                color="white",
                icon=ft.Icons.ADD,
                rtl=True,
                on_click=add,
            ),
        ],
        alignment=ft.MainAxisAlignment.CENTER,
    )

    page.add(
        ft.Column(
            controls=[
                row_image,
                row_tech,
                row_cou,
                txtname,
                txtemail,
                txtphone,
                txtcount,
                ft.Text(
                    "علامات الطالب - marks student",
                    text_align=ft.TextAlign.CENTER,
                    weight="bold",
                    size=14,
                    color="blue",
                ),
                rowmate1,
                rowmate2,
                ft.Divider(height=10, color=ft.Colors.TRANSPARENT),
                rowbtn,
                list_viw,
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )
    page.update()


ft.run(main)
