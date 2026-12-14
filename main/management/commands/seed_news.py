from datetime import timedelta
import random
from django.core.management.base import BaseCommand
from django.utils import timezone
from main.models import NewsCategory, Article

CATS = ["Sport", "Turizm", "O'zbekiston", "Dunyo", "Texnologiya", "E'lonlar", "Jamiyat", "Iqtisodiyot", "Madaniyat"]

# (bo'lim, sarlavha, qisqa mazmun, davomi) — hammasi NAMUNAVIY matn, admin paneldan o'zingiznikiga almashtiring
ARTICLES = [
    ("Sport", "O'zbekiston terma jamoasi xalqaro turnirda g'alaba qozondi", "Milliy terma jamoaimiz kuchli raqib ustidan qiyin o'yinda muhim g'alabaga erishdi.", "O'yin davomida jamoa a'zolari yaxshi tayyorgarlik ko'rsatdi va murabbiylarning strategiyasi samarali bo'ldi. Bu g'alaba mamlakatimiz sportini rivojlantirishga katta hissa qo'shadi."),
    ("Sport", "Yoshlar futbol turniri uchun jamoalar ro'yxati shakllandi", "Musobaqada turli viloyatlardan kelgan yosh futbolchilar o'z mahoratini namoyish etadi.", "Tashkilotchilar o'yinlar adolatli va xavfsiz o'tishi uchun hakamlar hamda shifokorlar bilan hamkorlik qilmoqda."),
    ("Sport", "Ertalabki yugurish: boshlovchilar uchun foydali maslahatlar", "Murabbiylar yugurishni qisqa masofadan boshlash va asta-sekin yuklamani oshirishni tavsiya etadi.", "To'g'ri poyabzal, suv ichish tartibi va yetarli dam olish jarohatlar xavfini kamaytirishga yordam beradi."),
    ("Turizm", "Samarqand shahri yangi turistik marshrutlarga ega bo'ldi", "Tarixiy obidalar atrofida qulay piyoda yo'llari va axborot taxtalari o'rnatildi.", "Sayyohlar uchun maxsus audio qo'llanmalar va ko'rgazmali markazlar ham tashkil etildi. Bu tashabbus shaharga tashrif buyuruvchilar sonini oshirishga xizmat qiladi."),
    ("Turizm", "Tog'li hududlarda ekoturizm rivojlanmoqda", "Mahalliy aholi tabiy manzaralarni saqlash va sayyohlarga xizmat ko'rsatish orqali daromad topmoqda.", "Loyihalar tabiatga zarar yetkazmasdan, aksincha unni asrashga yo'naltirilgan."),
    ("O'zbekiston", "Toshkentda yangi metro bekati qurilishi yakunlandi", "Yo'lovchilar qulayligi uchun zamonaviy jihozlar va maxus ko'taruvchilar o'rnatildi.", "Bekat ochilishi shahar transport tizimini yaxshilash va aholi harakatini tezlashtirishga yordam beradi."),
    ("O'zbekiston", "Qishloq xo'jaligi sohasida yangi texnologiyalar joriy etilmoqda", "Fermerlar sun'iy sug'orish va zamonaviy ekinlarni yetishtirish usullarini qo'llay boshladi.", "Natijada hosildorlik oshmoqda va suv resurslari tejalanmoqda."),
    ("Dunyo", "Xalqaro olimlar iqlim o'zgarishi bo'yicha hamkorlikni kuchaytirmoqda", "Tadqiqotchilar ma'lumot almashish va qo'shma loyihalarni kengaytirish zarurligini ta'kidlamoqda.", "Hamkorlik suv resurslarini boshqarish va qishloq xo'jaligini moslashtirish kabi yo'nalishlarni qamrab oladi."),
    ("Dunyo", "Turizm mavsumi oldidan sayohatchilarga amaliy tavsiyalar", "Mutaxassislar safarga chiqishdan oldin hujjatlar, sug'urta va yo'nalishni oldindan tekshirishni maslahat beradi.", "Shuningdek, rasmiy manbalardagi yangiliklarni kuzatib borish kutilmagan vaziyatlarda qulaylik yaratadi."),
    ("Texnologiya", "Sun'iy intellekt vositalari kundalik ishda qanday yordam beradi", "Foydalanuvchilar matn tayyorlash, tarjima va ma'lumotlarni tartiblashda sun'iy intellektdan tobora ko'proq foydalanmoqda.", "Mutaxassislar bunday vositalar natijasini har doim tekshirib ko'rishni va shaxsiy ma'lumotlarni ehtiyotkorlik bilan ulashishni maslahat beradi."),
    ("Texnologiya", "Smartfon batareyasini asrash bo'yicha oddiy tavsiyalar", "Qurilmani haddan tashqari qizdirmaslik va zaryadni me'yorida ushlab turish batareya umrini uzaytirishi mumkin.", "Shuningdek, ekran yorqinligini moslash va keraksiz ilovalarni fonda ishlashdan to'xtatish ham foydali."),
    ("Texnologiya", "Mahalliy dasturchilar yangi mobil ilova ustida ishlamoqda", "Yosh jamoa kundalik xizmatlarni bir joyga jamlaydigan mobil ilovaning sinov versiyasini tayyorlamoqda.", "Jamoa foydalanuvchilardan fikr-mulohaza yig'ib, ilovani bosqichma-bosqich takomillashtirishni rejalashtirgan."),
    ("E'lonlar", "Ish o'rinlari: IT sohasida yangi vakansiyalar", "Katta kompaniyalar dasturchilar, dizaynerlar va menejerlar qidiradi.", "Takliflar orasida masofaviy ish va moslashuvchan grafik variantlari ham mavjud. Qiziqqanlar CV va portfelini yuborishi mumkin."),
    ("E'lonlar", "Kvartira ijaraga beriladi: markaziy hudud", "Zamonaviy jihozlangan uylar oilalar va talabalar uchun mos.", "Uyingizda qulay sharoit yaratish uchun mebel va maishiy texnika mavjud."),
    ("Jamiyat", "Shaharlarda velosiped yo'laklarini kengaytirish muhokama qilindi", "Mutaxassislar shahar ichida xavfsiz velosiped yo'laklari tarmog'ini kengaytirish bo'yicha takliflarni ko'rib chiqdi.", "Muhokamada yo'l harakati xavfsizligi, yo'laklarning ulanishi va aholi uchun qulayliklar alohida ta'kidlandi. Takliflar keyingi bosqichda manfaatdor tomonlar bilan kelishiladi."),
    ("Jamiyat", "Maktablarda yozgi o'qish dasturlari uchun yangi yondashuv taklif etildi", "Ta'lim mutaxassislari o'quvchilarni dam olish kunlarida qiziqarli mashg'ulotlarga jalb qilish yo'llarini ko'rsatdi.", "Dasturda kitobxonlik, ijodiy to'garaklar va ochiq havoda o'tkaziladigan mashg'ulotlar uyg'unlashtirilgan. Ota-onalar fikri ham inobatga olinadi."),
    ("Iqtisodiyot", "Kichik biznes uchun raqamli to'lov yechimlari ommalashmoqda", "Tadbirkorlar naqd pulsiz hisob-kitobga o'tish vaqtni tejashini va xaridorlar ishonchini oshirishini aytmoqda.", "Ekspertlar bunday yechimlarni joriy qilishda xarajatlar, xavfsizlik va xodimlarni o'qitish masalalariga e'tibor berishni tavsiya qiladi."),
    ("Iqtisodiyot", "Mahalliy ishlab chiqaruvchilar eksport yo'nalishlarini o'rganmoqda", "Sanoat korxonalari yangi bozorlarga chiqish uchun sifat va qadoqlash standartlarini yangilamoqda.", "Tahlilchilar eksportni oshirishda logistika xarajatlari va raqobatbardosh narx muhim omil ekanini qayd etdi."),
    ("Madaniyat", "Kitobxonlik haftaligi doirasida uchrashuvlar o'tkaziladi", "Kutubxonalarda yozuvchilar va o'quvchilar ishtirokida suhbatlar hamda kitob taqdimotlari rejalashtirilgan.", "Tadbirlar bolalar va kattalar uchun alohida bo'limlardan iborat bo'lib, kirish hamma uchun ochiq."),
    ("Madaniyat", "Hunarmandchilik ko'rgazmasida an'anaviy buyumlar namoyish etildi", "Ustalar kulolchilik, kashtachilik va yog'och o'ymakorligi namunalarini tomoshabinlarga taqdim etdi.", "Ko'rgazma yosh avlodni milliy hunarmandchilik bilan tanishtirish va ustozlar tajribasini ulashishga xizmat qiladi."),
]


class Command(BaseCommand):
    help = "Namunaviy yangiliklar va bo'limlar yaratadi (python manage.py seed_news [--force])"

    def add_arguments(self, parser):
        parser.add_argument("--force", action="store_true", help="Mavjud maqolalarni o'chirib, qaytadan yaratadi")

    def handle(self, *args, **opts):
        if Article.objects.exists() and not opts["force"]:
            self.stdout.write("Maqolalar allaqachon bor. Qayta yaratish uchun --force ishlating.")
            return
        if opts["force"]:
            Article.objects.all().delete()
        cats = {n: NewsCategory.objects.get_or_create(name=n, defaults={"order": i})[0] for i, n in enumerate(CATS)}
        now, rnd = timezone.now(), random.Random(7)
        for i, (cat, title, summary, more) in enumerate(ARTICLES):
            Article.objects.create(
                title=title, summary=summary, body=f"{summary}\n\n{more}", category=cats[cat],
                author="Tahririyat", views=rnd.randint(120, 4800), is_featured=i in (0, 4, 7),
                published_at=now - timedelta(hours=i * 3 + 1),
            )
        self.stdout.write(self.style.SUCCESS(f"{len(CATS)} bo'lim va {len(ARTICLES)} namunaviy maqola yaratildi."))
