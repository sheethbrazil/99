# ==========================================================
# TurkixG1 Community Bot
# discord.py==2.4.0
# ==========================================================
# Features:
# - Ticket system
# - Server panel
# - Rules
# - Notification roles
# - Social media
# - New info
# - Staff Apply
# - Kick Staff Apply
# - Welcome message
# - Suggestion system
# - Auto replies
# - Absence system
# - /say
# - Auto default roles on startup and member join
#
# Put your token in environment variable:
# DISCORD_TOKEN
# ==========================================================

import os
import json
import asyncio
import logging
from typing import Optional, Dict, Any, List

import discord
from discord.ext import commands
from discord import app_commands

# ==========================================================
# CONFIG
# ==========================================================
TOKEN = os.getenv("DISCORD_TOKEN")
bot.run(TOKEN)
GUILD_ID = 1407568064987533473

# -------------------------
# CHANNELS
# -------------------------
TICKET_PANEL_CHANNEL_ID = 1468769718029779146
TICKET_CATEGORY_ID = 1468769662841126955
TICKET_LOG_CHANNEL_ID = 1471981262351634474

SERVER_PANEL_CHANNEL_ID = 1471983685703176376

WELCOME_CHANNEL_ID = 1429240464720134288
CHAT_CHANNEL_ID = 1471529008100282519
RULES_CHANNEL_ID = 1429240462014943243
LEVEL_INFO_CHANNEL_ID = 1429240470630043743

SUGGESTION_CHANNEL_ID = 1429240482583678998
SUGGESTION_MIRROR_CHANNEL_ID = 1492312089950294086

STAFF_APPLY_CHANNEL_ID = 1490081954656288990
KICK_STAFF_APPLY_CHANNEL_ID = 1490082219040178178

ABSENCE_PANEL_CHANNEL_ID = 1494073964950061318
ABSENCE_REQUEST_CHANNEL_ID = 1494074275785871560

# -------------------------
# ROLES
# -------------------------
GIRL_TICKET_ROLE_ID = 1488192711566561300
SUPPORT_TICKET_ROLE_ID = 1477411291856638044
ADMIN_TICKET_ROLE_ID = 1488194280710344776

TURKI_LIVE_ROLE_ID = 1492301102589280329
AJR_ROLE_ID = 1492300158786994287
HYPESQUAD_EVENTS_ROLE_ID = 1492300452597993552

# Staff Apply accepted roles
STAFF_ACCEPT_ROLE_1 = 1477411291856638044
STAFF_ACCEPT_ROLE_2 = 1482227629720342670

# Default roles for all members (startup + join)
DEFAULT_ROLE_IDS = [
    1427783336696217791,
    1492300158786994287,
    1492301102589280329,
    1492300452597993552,
]

# -------------------------
# EMOJIS
# -------------------------
WA_ALAYKUM_EMOJI_ID = 1458212400678440992
BRB_EMOJI_ID = 1472834069384396902

YOUTUBE_EMOJI_ID = 1492304250485735424
KICK_EMOJI_ID = 1488976120140533790
X_EMOJI_ID = 1471977160884355145
INSTAGRAM_EMOJI_ID = 1471977324059689062
SNAPCHAT_EMOJI_ID = 1471977043867467827
WHATSAPP_EMOJI_ID = 1471977202642845726

# -------------------------
# IMAGES
# -------------------------
TICKET_PANEL_IMAGE = "https://i.postimg.cc/44HwB7nw/bf065a3adff926c0.png"
TICKET_INFO_IMAGE = "https://i.postimg.cc/ZRG81H0y/79a2c5dc20d17b23.png"
SUCCESS_IMAGE = "https://i.postimg.cc/sfLq2CGn/copyright-success.png"
WAIT_IMAGE = "https://i.postimg.cc/MKVw2p3G/copyright-wait.png"

SERVER_PANEL_IMAGE = "https://i.postimg.cc/xdHMLH6X/unwatermarked-Gemini-Generated-Image-az90i7az90i7az90.png"
ROLES_IMAGE = "https://i.postimg.cc/9fjt8JRj/tsmym-bdwn-%CA%BFnwan.png"

APPLY_MAIN_IMAGE = "https://i.postimg.cc/hGtD8qDM/altqdym.png"
STAFF_TERMS_IMAGE = "https://i.postimg.cc/7ZY8dMF5/alastban-stf.png"
KICK_STAFF_TERMS_IMAGE = "https://i.postimg.cc/CxW7kws0/astbyan-kyk.png"

ABSENCE_PANEL_IMAGE = "https://i.postimg.cc/XJ4gZ5FL/nzam-alghyab.png"

# -------------------------
# SOCIAL LINKS
# -------------------------
YOUTUBE_URL = "https://www.youtube.com/@TurkizG1"
KICK_URL = "https://kick.com/turkixg1-b7"
X_URL = "https://x.com/turki_m18"
INSTAGRAM_URL = "https://www.instagram.com/turkixg1_b7?igsh=Y3ZlazN4a3B4eG40"
SNAPCHAT_URL = "https://www.snapchat.com/@turkima2024?invite_id=PVlkTG5q&locale=en_AE&share_id=XlDbRSSlQ1aIwmffPgbtwg&sid=c25b11fcd0b3451795624161cbba7e13"
WHATSAPP_URL = "https://whatsapp.com/channel/0029VbBbXRz5fM5bQJk4fR2i"

# -------------------------
# STYLE
# -------------------------
PURPLE = discord.Color.from_str("#8145b8")
SUCCESS = discord.Color.green()
ERROR = discord.Color.red()
GOLD = discord.Color.gold()

# -------------------------
# FILES
# -------------------------
PANEL_STORE_FILE = "panel_store.json"
TICKET_STORE_FILE = "tickets_store.json"
SUGGESTION_STORE_FILE = "suggestions_store.json"
ABSENCE_STORE_FILE = "absence_store.json"

logging.basicConfig(level=logging.INFO)

# ==========================================================
# STORAGE
# ==========================================================
def load_json(path: str, default: Any) -> Any:
    if not os.path.exists(path):
        return default
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default

def save_json(path: str, data: Any) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

panel_store = load_json(PANEL_STORE_FILE, {})
tickets_store: Dict[str, Dict[str, Any]] = load_json(TICKET_STORE_FILE, {})
suggestions_store: Dict[str, Dict[str, Any]] = load_json(SUGGESTION_STORE_FILE, {})
absence_store: Dict[str, Dict[str, Any]] = load_json(ABSENCE_STORE_FILE, {})

# ==========================================================
# BOT
# ==========================================================
intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# ==========================================================
# HELPERS
# ==========================================================
def mention_channel(channel_id: int) -> str:
    return f"<#{channel_id}>"

def mention_role(role_id: int) -> str:
    return f"<@&{role_id}>"

def mention_user(user_id: int) -> str:
    return f"<@{user_id}>"

def get_guild_emoji(guild: Optional[discord.Guild], emoji_id: int, fallback: str) -> str:
    if guild is None:
        return fallback
    emoji = guild.get_emoji(emoji_id)
    return str(emoji) if emoji else fallback

def is_ticket_staff(member: discord.Member) -> bool:
    allowed = {GIRL_TICKET_ROLE_ID, SUPPORT_TICKET_ROLE_ID, ADMIN_TICKET_ROLE_ID}
    return member.guild_permissions.administrator or any(r.id in allowed for r in member.roles)

def is_support_staff(member: discord.Member) -> bool:
    return member.guild_permissions.administrator or any(r.id == SUPPORT_TICKET_ROLE_ID for r in member.roles)

def permission_denied_embed() -> discord.Embed:
    return discord.Embed(
        title="Permission Denied",
        description="You do not have permission to use this button.",
        color=ERROR,
    )

async def safe_dm(
    user: discord.abc.User,
    content: Optional[str] = None,
    embed: Optional[discord.Embed] = None,
    view: Optional[discord.ui.View] = None
) -> None:
    try:
        await user.send(content=content, embed=embed, view=view)
    except Exception:
        pass

def get_main_guild() -> Optional[discord.Guild]:
    return bot.get_guild(GUILD_ID)

async def get_request_channel() -> Optional[discord.TextChannel]:
    guild = get_main_guild()
    if guild is None:
        return None
    channel = guild.get_channel(ABSENCE_REQUEST_CHANNEL_ID)
    return channel if isinstance(channel, discord.TextChannel) else None

async def get_panel_channel(channel_id: int) -> Optional[discord.TextChannel]:
    guild = get_main_guild()
    if guild is None:
        return None
    channel = guild.get_channel(channel_id)
    return channel if isinstance(channel, discord.TextChannel) else None

def disable_view(view: discord.ui.View) -> None:
    for child in view.children:
        child.disabled = True

def decision_success_message(accepted: bool, reason: Optional[str] = None, kind: str = "Staff") -> str:
    if accepted:
        text = (
            f"تهانينا!\n"
            f"تم قبول تقديمك في {kind} بنجاح.\n"
            f"نتمنى لك التوفيق، وننتظر منك الالتزام والتفاعل وإثبات نفسك مع الفريق. 🌟"
        )
        if reason:
            text += f"\n\nالسبب / الملاحظة من الإدارة:\n{reason}"
        return text

    text = (
        "شكرًا لك على تقديمك.\n"
        "للأسف تم رفض طلبك في الوقت الحالي.\n"
        "هذا لا يعني أنك غير مناسب، وقد تكون هناك أسباب تتعلق بالمفاضلة أو الشروط الحالية.\n"
        "استمر في التفاعل وتطوير نفسك، وقد تكون لك فرصة قوية جدًا في المرات القادمة. 🤍"
    )
    if reason:
        text += f"\n\nالسبب من الإدارة:\n{reason}"
    return text

async def assign_default_roles_to_member(member: discord.Member) -> None:
    roles_to_add = []
    for role_id in DEFAULT_ROLE_IDS:
        role = member.guild.get_role(role_id)
        if role is not None and role not in member.roles:
            roles_to_add.append(role)

    if roles_to_add:
        try:
            await member.add_roles(*roles_to_add, reason="Auto default roles")
        except Exception:
            pass

async def assign_default_roles_to_all_members() -> None:
    guild = get_main_guild()
    if guild is None:
        return

    for member in guild.members:
        if member.bot:
            continue
        await assign_default_roles_to_member(member)

# ==========================================================
# EMBEDS
# ==========================================================
def ticket_panel_embed() -> discord.Embed:
    embed = discord.Embed(
        title="Ticket System",
        description=(
            "Welcome to the ticket system, here you can open a ticket and get help from the staff team.\n\n"
            "*Please read the rules before opening a ticket.*"
        ),
        color=PURPLE,
    )
    embed.set_image(url=TICKET_PANEL_IMAGE)
    return embed

def ticket_info_embed() -> discord.Embed:
    embed = discord.Embed(
        title="Ticket System",
        description=(
            "Welcome to the ticket system, here you can open a ticket and get help from the staff team.\n\n"
            "*Please read the rules before opening a ticket.*"
        ),
        color=PURPLE,
    )
    embed.set_image(url=TICKET_INFO_IMAGE)
    return embed

def ticket_created_success_embed() -> discord.Embed:
    embed = discord.Embed(
        title="Ticket Created",
        description="Your ticket has been created successfully.",
        color=SUCCESS,
    )
    embed.set_image(url=SUCCESS_IMAGE)
    return embed

def ticket_waiting_embed(ticket_type_label: str) -> discord.Embed:
    embed = discord.Embed(
        title=f"Ticket Created - {ticket_type_label}",
        description="Please wait for the staff to assist you, To save time, please write the full reason for opening the ticket.",
        color=PURPLE,
    )
    embed.set_image(url=WAIT_IMAGE)
    return embed

def ticket_reason_embed(reason: str) -> discord.Embed:
    return discord.Embed(title="Ticket System - Reason", description=reason, color=PURPLE)

def ticket_claimed_embed(admin: discord.Member) -> discord.Embed:
    embed = discord.Embed(
        title="Ticket System",
        description=f"The ticket has been claimed by {admin.mention}.",
        color=SUCCESS,
    )
    embed.set_image(url=SUCCESS_IMAGE)
    return embed

def rules_main_embed() -> discord.Embed:
    desc = (
        "# قوانين السيرفر\n"
        "احترام جميع الأعضاء والآراء\n"
        "يمنع النشر بأي شكل من الأشكال ، سواء لسيرفرات أو لقنوات أو حسابات إلخ ، المسموح فقط قنوات تركي وشخص استريمر \n"
        "يمنع السب والتحريض على المشاكل والمظاهرات بكل أنواعها\n"
        "يمنع مضايقه الآخرين حتى لو كان مزاحًا ، نظام خويي و خويي هاد ب خاص حقكم مو هنا\n"
        "يمنع استخدام (البلوقين) منعًا باتا عقوبتها حظرك من السيرفر\n"
        "يمنع نشر التحذيرات التي تم ارسالها من الادارة او نشر محتوى التذاكر الخاصة بالدعم الفني في السيرفر\n"
        "عدم إزعاج الإدارة إلا للضرورة\n"
        "يمنع التطرق للمواضيع الخارجة عن حدود الآداب العامة أو للمواضيع الشاذة وإلخ\n"
        "يمنع طلب الرتب أو التلميح لذلك , الإدارة العليا لها الحرية باختيار وإعطاء الرتب وهم اعلم بمن يستحقها\n"
        "يمنع طلب المال أو أي شيء مماثل له سواء مال في لعبه أو غيرها وإلخ\n"
        "يمنع التطرق للمواضيع السياسية , الدينية , العرقية , العنصرية وإلخ بأي شكل من الأشكال\n"
        "يمنع وضع صورة او اسم مخل بآداب وعادات مجتمعنا\n"
        "يمنع الحرق المسلسلات والأفلام والإنمي والمباريات ما عدا البثوث\n"
        "لكل شات وظيفة مخصصه , يمنع استخدام أي شات بطريقة مخالفة لوظيفته الأساسية\n"
        "يمنع إعطاء حسابك لأشخاص آخرين\n"
        "يمنع البيع والشراء والترويج بجميع أنواعه منعا باتا\n"
        "يمنع السبام بكل أشكاله (تكرار الكلام ، الرسائل ، النقاط)\n"
        "يمنع كتابة كود TG1 بطريقة خاطئة \n"
        "ممنوع تمنشن شونق او استريمرز و يُمنع منشن جميع صناع المحتوى كذلك \n"
        "يمنع تشفير السب و التحدث او جلب سيره الاجندات مثل المثلين والمتحولين والإهانات بأي شكل من الأشكال مثل كلمة عمك ، طفل ...الخ\n"
        "يمنع التدخل بالقرارات الإدارية وتعاند عليهم وتقليل من شائنهم ، فنحن أعلم بما نفعل\n"
        "عدم انتحال شخصية إداري أو ستريمر أو أو اي شخصية في الالعاب فايف ام أو أي رتبة شرفية في السيرفر\n\n"
        "# ملاحظــات\n"
        "يوجد بعض القوانين المخصصة لبعض الرومات الرجاء رويتها ، اضغط على الأزرار التي في أسفل الرسالة\n"
        f"إذا كانت لديك شكوى أو مشكلة توجه إلى {mention_channel(TICKET_PANEL_CHANNEL_ID)} واطلب المساعدة\n"
        "لسنا مسؤولين عن المشكلات الخارجية الآتية من سيرفرات أخرى\n"
        "لسنا مسؤولين عن الأشخاص الذين لم يتطلعوا على القوانين\n"
        "مخالفتك لـ هذه القوانين ستعرضك للعقوبات"
    )
    return discord.Embed(title="قوانين السيرفر", description=desc, color=PURPLE)

def public_chat_rules_embed() -> discord.Embed:
    desc = (
        "الحد المسموح للإيموجيات 15 فقط\n"
        "الحد المسموح للمنشن 10 فقط\n"
        "الحد المسموح بالحرف 350 وبعدها يحذفها البوت\n"
        "الحد المسموح للصور في الرسالة على حسب الحد الطبيعي للديسكورد ويتغير مع تحديثات ديسكورد، حاليا هو 10\n"
        "مواضيع الحب ممنوعة بأي شكل من الأشكال\n"
        "يمنع منشن الإدارة العليا\n"
        "يمنع التحدث بغير اللغة العربية والإنجليزية وعدم التكلم بلغة غير مفهومة يشمل الرسائل والفيديوهات والصور ..إلخ\n"
        "يمنع فتح المواضيع المشكوك فيها سواء (دينية، عرقية إلخ)\n"
        "يمنع تشويه منظر الشات بأي شكل من الأشكال\n"
        "يمنع قول (أهينك) أو مشابه لها\n"
        "ممنوع انتحال شغل الإدارة يعني ممنوع تقول لشخص مثلا المنشن حده يوجد إدارة تنفذ الشغل"
    )
    return discord.Embed(title="قوانين الشات العام", description=desc, color=PURPLE)

def kick_chat_rules_embed() -> discord.Embed:
    desc = (
        "يُمنع تكرار ما تقوله الإدارة\n"
        "يُحظر نشر معلومات غير مؤكدة أو كاذبة، مثل أوقات البث، حيث أن الجهة المسؤولة عن نشر مواقيت البث هي الإدارة فقط\n"
        "يُمنع التحدث في مواضيع لا تخص محتوى البث أو أحمد بشكل عام. أي حديث خارج عن هذا السياق في الشات العام\n"
        "يُحظر الجدال مع الإدارة أو التسبب في مشاكل أو إحداث فوضى في الشات\n"
        "يُمنع الرد على الأعضاء في حال وجود الإدارة في الشات\n"
        "التشكيك في كلام الإدارة أو تكرار الأسئلة أو إزعاج الإداريين غير مسموح\n"
        "يُحظر تقمص أي شخصية من شخصيات قراند بأي شكل من الأشكال\n"
        "يُمنع إستعمال الستيكرات\n"
        "يُمنع الغلط على اي ستريمر او صانع محتوى\n"
        "يُمنع قول كم تبقى على البث ( باقي دقيقه الخ..)\n"
        "يُمنع التوقعات و الاحاسيس بجميع اشكالها في الشات لتجنب الهبد ( اتوقع مافي بث ، احتمال مافي بث )\n"
        "يُمنع السطاوة و الجداول و التهوي"
    )
    return discord.Embed(title="قوانين الشات الكيك", description=desc, color=PURPLE)

def notification_roles_embed() -> discord.Embed:
    embed = discord.Embed(
        title="Notification Roles",
        description="الجميع معتمد بأشياء مختلفة للتأكد من أنك فقط تأخذ رتب ذات صلة بك، ويمكنك اختيار الإشعارات التي ترغب في الاشتراك فيها. ما عليك سوى الضغط على الزر في الأسفل",
        color=PURPLE,
    )
    embed.set_thumbnail(url=ROLES_IMAGE)
    return embed

def social_media_embed() -> discord.Embed:
    embed = discord.Embed(
        title="وسائل التواصل الاجتماعي",
        description="اهلاً وسهلاً بك في قسم وسائل التواصل الاجتماعي الخاصة بتركي، يمكنك الوصول إلى جميع الحسابات الرسمية عن طريق الأزرار الموجودة بالأسفل.",
        color=PURPLE,
    )
    embed.set_thumbnail(url=ROLES_IMAGE)
    return embed

def server_panel_embed() -> discord.Embed:
    embed = discord.Embed(
        description=(
            "شكر لانضمامك في خادم TurkixG1 Community الرسمي\n"
            "يمكنك مشاهدة جميع القوانين والأنظمة، ولا ننسى أيضًا أنه يمكنك أخذ رتبه من رتب الإشعارات عن طريق الأزرار الموجودة ب الأسفل ، وفي حال تريد فهم السيرفر بشكل افضل وأجمل يمكنك الضغط على زر قراءة المعلومات"
        ),
        color=PURPLE,
    )
    embed.set_image(url=SERVER_PANEL_IMAGE)
    return embed

def welcome_embed(member: discord.Member) -> discord.Embed:
    embed = discord.Embed(
        title="👋 Welcome!",
        description=(
            f"Welcome {member.mention} !\n\n"
            f"💬 Say Hi in {mention_channel(CHAT_CHANNEL_ID)}\n"
            f"📜 Check Rules {mention_channel(RULES_CHANNEL_ID)}\n"
            f"🛠️ Support in {mention_channel(TICKET_PANEL_CHANNEL_ID)}\n\n"
            f"Member #{member.guild.member_count}"
        ),
        color=GOLD,
    )
    embed.set_thumbnail(url=member.display_avatar.url)
    return embed

def suggestion_embed(text: str, author: discord.Member, status: str = "pending", upvotes: int = 0, downvotes: int = 0) -> discord.Embed:
    color = PURPLE
    status_text = "⏳ Pending"

    if status == "accepted":
        color = SUCCESS
        status_text = "✅ Accepted"
    elif status == "rejected":
        color = ERROR
        status_text = "❌ Rejected"

    embed = discord.Embed(title="📝 New Suggestion", color=color)
    embed.add_field(name="Suggestion", value=text[:1024], inline=False)
    embed.add_field(name="Status", value=f"{status_text}\n\n👍 Support: {upvotes}\n👎 Reject: {downvotes}", inline=False)
    embed.set_footer(text=f"Suggested by {author} • {discord.utils.utcnow().strftime('%Y-%m-%d %H:%M UTC')}")
    embed.set_thumbnail(url=author.display_avatar.url)
    return embed

def application_embed(title: str, applicant: discord.Member, fields: List[tuple[str, str]]) -> discord.Embed:
    embed = discord.Embed(title=title, description=f"Applicant: {applicant.mention}\nUser ID: `{applicant.id}`", color=PURPLE)
    for name, value in fields:
        embed.add_field(name=name, value=value or "-", inline=False)
    embed.set_thumbnail(url=applicant.display_avatar.url)
    return embed

def absence_panel_embed() -> discord.Embed:
    embed = discord.Embed(color=PURPLE)
    embed.set_image(url=ABSENCE_PANEL_IMAGE)
    return embed

def absence_request_embed(member: discord.Member, reason: str, start_date: str, end_date: str) -> discord.Embed:
    embed = discord.Embed(title="طلب غياب جديد", color=PURPLE)
    embed.add_field(name="الإداري", value=member.mention, inline=False)
    embed.add_field(name="User ID", value=str(member.id), inline=False)
    embed.add_field(name="السبب", value=reason, inline=False)
    embed.add_field(name="البداية", value=start_date, inline=True)
    embed.add_field(name="النهاية", value=end_date, inline=True)
    embed.add_field(name="الحالة", value="قيد المراجعة", inline=False)
    embed.set_thumbnail(url=member.display_avatar.url)
    return embed

def absence_extend_embed(user_mention: str, user_id: int, old_end: str, new_end: str, reason: str) -> discord.Embed:
    embed = discord.Embed(title="طلب تمديد إجازة", color=PURPLE)
    embed.add_field(name="الإداري", value=user_mention, inline=False)
    embed.add_field(name="User ID", value=str(user_id), inline=False)
    embed.add_field(name="النهاية القديمة", value=old_end, inline=True)
    embed.add_field(name="النهاية الجديدة", value=new_end, inline=True)
    embed.add_field(name="السبب", value=reason, inline=False)
    embed.add_field(name="الحالة", value="قيد المراجعة", inline=False)
    return embed

# ==========================================================
# SUGGESTION SYSTEM
# ==========================================================
class SuggestionView(discord.ui.View):
    def __init__(self, suggestion_id: str, disabled: bool = False):
        super().__init__(timeout=None)
        self.suggestion_id = suggestion_id

        upvote_btn = discord.ui.Button(label="👍", style=discord.ButtonStyle.secondary, custom_id=f"sug_up_{suggestion_id}")
        upvote_btn.callback = self.upvote_callback
        upvote_btn.disabled = disabled
        self.add_item(upvote_btn)

        downvote_btn = discord.ui.Button(label="👎", style=discord.ButtonStyle.secondary, custom_id=f"sug_down_{suggestion_id}")
        downvote_btn.callback = self.downvote_callback
        downvote_btn.disabled = disabled
        self.add_item(downvote_btn)

        accept_btn = discord.ui.Button(label="قبول", style=discord.ButtonStyle.success, custom_id=f"sug_acc_{suggestion_id}")
        accept_btn.callback = self.accept_callback
        accept_btn.disabled = disabled
        self.add_item(accept_btn)

        reject_btn = discord.ui.Button(label="رفض", style=discord.ButtonStyle.danger, custom_id=f"sug_rej_{suggestion_id}")
        reject_btn.callback = self.reject_callback
        reject_btn.disabled = disabled
        self.add_item(reject_btn)

    async def update_votes(self, interaction: discord.Interaction, vote_type: str):
        data = suggestions_store.get(self.suggestion_id)
        if not data:
            return await interaction.response.send_message("الاقتراح غير موجود.", ephemeral=True)
        
        user_id = str(interaction.user.id)
        other_type = "downvotes" if vote_type == "upvotes" else "upvotes"

        if user_id in data[other_type]:
            del data[other_type][user_id]
        
        if user_id in data[vote_type]:
            del data[vote_type][user_id]
        else:
            data[vote_type][user_id] = True
        
        suggestions_store[self.suggestion_id] = data
        save_json(SUGGESTION_STORE_FILE, suggestions_store)

        guild = interaction.guild
        member = guild.get_member(data["author_id"])
        if not member:
            try: member = await guild.fetch_member(data["author_id"])
            except: member = interaction.user
        
        embed = suggestion_embed(data["text"], member, data["status"], len(data["upvotes"]), len(data["downvotes"]))
        await interaction.response.edit_message(embed=embed, view=self)

    async def upvote_callback(self, interaction: discord.Interaction):
        await self.update_votes(interaction, "upvotes")

    async def downvote_callback(self, interaction: discord.Interaction):
        await self.update_votes(interaction, "downvotes")

    async def decide(self, interaction: discord.Interaction, status: str):
        if not is_support_staff(interaction.user):
            return await interaction.response.send_message(embed=permission_denied_embed(), ephemeral=True)
        
        data = suggestions_store.get(self.suggestion_id)
        if not data:
            return await interaction.response.send_message("الاقتراح غير موجود.", ephemeral=True)
            
        data["status"] = status
        suggestions_store[self.suggestion_id] = data
        save_json(SUGGESTION_STORE_FILE, suggestions_store)

        for child in self.children:
            child.disabled = True

        guild = interaction.guild
        member = guild.get_member(data["author_id"])
        if not member:
            try: member = await guild.fetch_member(data["author_id"])
            except: member = interaction.user

        embed = suggestion_embed(data["text"], member, data["status"], len(data["upvotes"]), len(data["downvotes"]))
        await interaction.response.edit_message(embed=embed, view=self)

    async def accept_callback(self, interaction: discord.Interaction):
        await self.decide(interaction, "accepted")

    async def reject_callback(self, interaction: discord.Interaction):
        await self.decide(interaction, "rejected")

# ==========================================================
# APPLY SYSTEM
# ==========================================================
class StaffApplyModal(discord.ui.Modal, title="Staff Application"):
    name_input = discord.ui.TextInput(label="الاسم", placeholder="اسمك الحقيقي", required=True)
    age_input = discord.ui.TextInput(label="العمر", placeholder="عمرك", required=True)
    experience_input = discord.ui.TextInput(label="الخبرة", placeholder="خبراتك السابقة", style=discord.TextStyle.paragraph, required=True)
    hours_input = discord.ui.TextInput(label="ساعات التفاعل", placeholder="كم ساعة تقدر تتفاعل باليوم؟", required=True)

    async def on_submit(self, interaction: discord.Interaction):
        channel = interaction.guild.get_channel(STAFF_APPLY_CHANNEL_ID)
        if channel:
            embed = application_embed(
                "New Staff Application",
                interaction.user,
                [
                    ("الاسم", str(self.name_input)), 
                    ("العمر", str(self.age_input)), 
                    ("الخبرة", str(self.experience_input)), 
                    ("ساعات التفاعل", str(self.hours_input))
                ]
            )
            await channel.send(embed=embed, view=ApplicationDecisionView(interaction.user.id, "Staff"))
        await interaction.response.send_message("تم إرسال تقديمك بنجاح ✅", ephemeral=True)

class KickStaffApplyModal(discord.ui.Modal, title="Kick Staff Application"):
    name_input = discord.ui.TextInput(label="الاسم", placeholder="اسمك الحقيقي", required=True)
    age_input = discord.ui.TextInput(label="العمر", placeholder="عمرك", required=True)
    experience_input = discord.ui.TextInput(label="الخبرة", placeholder="خبراتك السابقة في منصة كيك", style=discord.TextStyle.paragraph, required=True)

    async def on_submit(self, interaction: discord.Interaction):
        channel = interaction.guild.get_channel(KICK_STAFF_APPLY_CHANNEL_ID)
        if channel:
            embed = application_embed(
                "New Kick Staff Application",
                interaction.user,
                [
                    ("الاسم", str(self.name_input)), 
                    ("العمر", str(self.age_input)), 
                    ("الخبرة", str(self.experience_input))
                ]
            )
            await channel.send(embed=embed, view=ApplicationDecisionView(interaction.user.id, "Kick Staff"))
        await interaction.response.send_message("تم إرسال تقديمك بنجاح ✅", ephemeral=True)

class ApplyMainView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        
        staff_btn = discord.ui.Button(label="تقديم إدارة ديسكورد", style=discord.ButtonStyle.primary, custom_id="btn_staff_apply")
        staff_btn.callback = self.staff_apply
        self.add_item(staff_btn)
        
        kick_btn = discord.ui.Button(label="تقديم إدارة كيك", style=discord.ButtonStyle.primary, custom_id="btn_kick_staff_apply")
        kick_btn.callback = self.kick_staff_apply
        self.add_item(kick_btn)

    async def staff_apply(self, interaction: discord.Interaction):
        await interaction.response.send_modal(StaffApplyModal())

    async def kick_staff_apply(self, interaction: discord.Interaction):
        await interaction.response.send_modal(KickStaffApplyModal())

class ApplicationDecisionView(discord.ui.View):
    def __init__(self, applicant_id: int, kind: str):
        super().__init__(timeout=None)
        self.applicant_id = applicant_id
        self.kind = kind
        
        acc_btn = discord.ui.Button(label="Accept", style=discord.ButtonStyle.success, custom_id=f"app_acc_{applicant_id}")
        acc_btn.callback = self.accept_callback
        self.add_item(acc_btn)
        
        rej_btn = discord.ui.Button(label="Reject", style=discord.ButtonStyle.danger, custom_id=f"app_rej_{applicant_id}")
        rej_btn.callback = self.reject_callback
        self.add_item(rej_btn)

    async def accept_callback(self, interaction: discord.Interaction):
        if not is_support_staff(interaction.user):
            return await interaction.response.send_message(embed=permission_denied_embed(), ephemeral=True)
        
        applicant = interaction.guild.get_member(self.applicant_id)
        if applicant:
            try:
                role1 = interaction.guild.get_role(STAFF_ACCEPT_ROLE_1)
                role2 = interaction.guild.get_role(STAFF_ACCEPT_ROLE_2)
                roles_to_add = [r for r in [role1, role2] if r is not None]
                if roles_to_add:
                    await applicant.add_roles(*roles_to_add, reason="Application accepted")
            except Exception: pass
            await safe_dm(applicant, content=decision_success_message(True, kind=self.kind))
        
        embed = interaction.message.embeds[0]
        embed.color = SUCCESS
        embed.add_field(name="Status", value=f"Accepted by {interaction.user.mention}", inline=False)
        disable_view(self)
        await interaction.response.edit_message(embed=embed, view=self)

    async def reject_callback(self, interaction: discord.Interaction):
        if not is_support_staff(interaction.user):
            return await interaction.response.send_message(embed=permission_denied_embed(), ephemeral=True)
        
        applicant = interaction.guild.get_member(self.applicant_id)
        if applicant:
            await safe_dm(applicant, content=decision_success_message(False, kind=self.kind))
        
        embed = interaction.message.embeds[0]
        embed.color = ERROR
        embed.add_field(name="Status", value=f"Rejected by {interaction.user.mention}", inline=False)
        disable_view(self)
        await interaction.response.edit_message(embed=embed, view=self)

# ==========================================================
# TICKET SYSTEM
# ==========================================================
class TicketCreatedLinkView(discord.ui.View):
    def __init__(self, guild_id: int, channel_id: int):
        super().__init__(timeout=180)
        self.add_item(
            discord.ui.Button(
                label="Go to Ticket",
                style=discord.ButtonStyle.link,
                url=f"https://discord.com/channels/{guild_id}/{channel_id}",
            )
        )

class SomeInformationMainButton(discord.ui.Button):
    def __init__(self):
        super().__init__(label="Some Information", style=discord.ButtonStyle.secondary, custom_id="main_some_information")

    async def callback(self, interaction: discord.Interaction):
        embed = discord.Embed(color=PURPLE)
        embed.set_image(url=TICKET_INFO_IMAGE)
        await interaction.response.send_message(embed=embed, ephemeral=True)

class SomeInformationEphemeralButton(discord.ui.Button):
    def __init__(self):
        super().__init__(label="Some Information", style=discord.ButtonStyle.secondary, custom_id="ephemeral_some_info")

    async def callback(self, interaction: discord.Interaction):
        embed = discord.Embed(color=PURPLE)
        embed.set_image(url=TICKET_INFO_IMAGE)
        await interaction.response.send_message(embed=embed, ephemeral=True)

class TicketTypeSelect(discord.ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(label="Administrator Ticket", description="Open a ticket to speak to an administrator.", value="administrator"),
            discord.SelectOption(label="Support Ticket", description="Open a ticket for support.", value="support"),
            discord.SelectOption(label="Girl Ticket", description="Open a support ticket for girls only.", value="girl"),
        ]
        super().__init__(
            placeholder="Please select a type to open a ticket.",
            min_values=1,
            max_values=1,
            options=options,
            custom_id="ticket_type_select",
        )

    async def callback(self, interaction: discord.Interaction):
        await interaction.response.send_modal(TicketReasonModal(self.values[0]))

class TicketEphemeralOpenView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=300)
        self.add_item(TicketTypeSelect())
        self.add_item(SomeInformationEphemeralButton())

class OpenTicketButton(discord.ui.Button):
    def __init__(self):
        super().__init__(label="Open Ticket", style=discord.ButtonStyle.success, custom_id="open_ticket_button")

    async def callback(self, interaction: discord.Interaction):
        await interaction.response.send_message(embed=ticket_info_embed(), view=TicketEphemeralOpenView(), ephemeral=True)

class TicketMainPanelView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(OpenTicketButton())
        self.add_item(SomeInformationMainButton())

class TicketReasonModal(discord.ui.Modal, title="Ticket System"):
    def __init__(self, ticket_type: str):
        super().__init__()
        self.ticket_type = ticket_type
        self.reason = discord.ui.TextInput(
            label="Reason",
            placeholder="Please provide all the details of the reason for opening the ticket.",
            required=True,
            style=discord.TextStyle.paragraph,
            max_length=1000,
        )
        self.add_item(self.reason)

    async def on_submit(self, interaction: discord.Interaction):
        guild = interaction.guild
        if guild is None:
            return

        category = guild.get_channel(TICKET_CATEGORY_ID)
        if not isinstance(category, discord.CategoryChannel):
            await interaction.response.send_message("Ticket category not found.", ephemeral=True)
            return

        role_id = {
            "administrator": ADMIN_TICKET_ROLE_ID,
            "support": SUPPORT_TICKET_ROLE_ID,
            "girl": GIRL_TICKET_ROLE_ID,
        }[self.ticket_type]

        type_label = {
            "administrator": "Administrator Ticket",
            "support": "Support Ticket",
            "girl": "Girl Ticket",
        }[self.ticket_type]

        overwrites = {
            guild.default_role: discord.PermissionOverwrite(view_channel=False),
            interaction.user: discord.PermissionOverwrite(
                view_channel=True, send_messages=True, read_message_history=True, attach_files=True, embed_links=True
            ),
            guild.me: discord.PermissionOverwrite(
                view_channel=True, send_messages=True, manage_channels=True, manage_messages=True,
                read_message_history=True, attach_files=True, embed_links=True
            ),
        }

        target_role = guild.get_role(role_id)
        if target_role:
            overwrites[target_role] = discord.PermissionOverwrite(
                view_channel=True, send_messages=True, read_message_history=True, manage_messages=True
            )

        base_name = interaction.user.name.lower().replace(" ", "-")
        channel_name = f"{self.ticket_type}-{base_name}"[:95]

        channel = await guild.create_text_channel(
            name=channel_name,
            category=category,
            overwrites=overwrites,
            reason=f"Ticket for {interaction.user} - {self.ticket_type}",
        )

        tickets_store[str(channel.id)] = {
            "owner_id": interaction.user.id,
            "claimed_by": None,
            "ticket_type": self.ticket_type,
            "ticket_type_label": type_label,
            "role_id": role_id,
            "reason": str(self.reason),
        }
        save_json(TICKET_STORE_FILE, tickets_store)

        starter = await channel.send(
            content=f"{interaction.user.mention} │ {mention_role(role_id)}",
            embeds=[ticket_waiting_embed(type_label), ticket_reason_embed(str(self.reason))],
            view=TicketControlsView(channel.id),
        )
        try:
            await starter.pin(reason="Ticket starter message")
        except Exception:
            pass

        await interaction.response.send_message(
            embed=ticket_created_success_embed(),
            view=TicketCreatedLinkView(guild.id, channel.id),
            ephemeral=True,
        )

class TicketCloseModal(discord.ui.Modal, title="Close Ticket"):
    def __init__(self, ticket_channel_id: int):
        super().__init__()
        self.ticket_channel_id = ticket_channel_id
        self.reason = discord.ui.TextInput(
            label="Reason (optional)",
            placeholder="Write a reason or leave blank.",
            required=False,
            style=discord.TextStyle.paragraph,
            max_length=300,
        )
        self.add_item(self.reason)

    async def on_submit(self, interaction: discord.Interaction):
        data = tickets_store.get(str(self.ticket_channel_id))
        if not data:
            await interaction.response.send_message("Ticket data not found.", ephemeral=True)
            return

        log_channel = interaction.guild.get_channel(TICKET_LOG_CHANNEL_ID) if interaction.guild else None
        owner_id = data.get("owner_id")
        ticket_type_label = data.get("ticket_type_label", "Unknown")

        if isinstance(log_channel, discord.TextChannel):
            await log_channel.send(
                f"العضو: {mention_user(owner_id)}\n"
                f"الاداري: {interaction.user.mention}\n"
                f"النوع: {ticket_type_label}"
            )

        await interaction.response.send_message("Closing ticket...", ephemeral=True)
        await asyncio.sleep(2)

        channel = interaction.channel
        if isinstance(channel, discord.TextChannel):
            try:
                await channel.delete(reason=f"Ticket closed by {interaction.user}")
            except Exception:
                pass

        tickets_store.pop(str(self.ticket_channel_id), None)
        save_json(TICKET_STORE_FILE, tickets_store)

class TicketCloseButton(discord.ui.Button):
    def __init__(self, ticket_channel_id: int):
        super().__init__(label="Close", style=discord.ButtonStyle.danger, custom_id=f"ticket_close_{ticket_channel_id}")
        self.ticket_channel_id = ticket_channel_id

    async def callback(self, interaction: discord.Interaction):
        if not isinstance(interaction.user, discord.Member) or not is_ticket_staff(interaction.user):
            await interaction.response.send_message(embed=permission_denied_embed(), ephemeral=True)
            return
        await interaction.response.send_modal(TicketCloseModal(self.ticket_channel_id))

class TicketClaimButton(discord.ui.Button):
    def __init__(self, ticket_channel_id: int):
        super().__init__(label="Claim", style=discord.ButtonStyle.success, custom_id=f"ticket_claim_{ticket_channel_id}")

    async def callback(self, interaction: discord.Interaction):
        if not isinstance(interaction.user, discord.Member) or not is_ticket_staff(interaction.user):
            await interaction.response.send_message(embed=permission_denied_embed(), ephemeral=True)
            return

        channel_id = int(self.custom_id.split("_")[-1])
        data = tickets_store.get(str(channel_id))
        if not data:
            await interaction.response.send_message("Ticket data not found.", ephemeral=True)
            return

        if data.get("claimed_by"):
            await interaction.response.send_message("This ticket has already been claimed.", ephemeral=True)
            return

        data["claimed_by"] = interaction.user.id
        tickets_store[str(channel_id)] = data
        save_json(TICKET_STORE_FILE, tickets_store)

        for child in self.view.children:
            if isinstance(child, TicketClaimButton):
                child.disabled = True

        await interaction.response.edit_message(view=self.view)
        await interaction.followup.send(embed=ticket_claimed_embed(interaction.user))

class TicketOptionsButton(discord.ui.Button):
    def __init__(self, ticket_channel_id: int):
        super().__init__(label="Options", style=discord.ButtonStyle.secondary, custom_id=f"ticket_options_{ticket_channel_id}")

    async def callback(self, interaction: discord.Interaction):
        if not isinstance(interaction.user, discord.Member) or not is_ticket_staff(interaction.user):
            await interaction.response.send_message(embed=permission_denied_embed(), ephemeral=True)
            return
        await interaction.response.send_message("No extra options configured yet.", ephemeral=True)

class TicketControlsView(discord.ui.View):
    def __init__(self, ticket_channel_id: int):
        super().__init__(timeout=None)
        self.add_item(TicketCloseButton(ticket_channel_id))
        self.add_item(TicketClaimButton(ticket_channel_id))
        self.add_item(TicketOptionsButton(ticket_channel_id))

# ==========================================================
# RULES
# ==========================================================
class RulesButton(discord.ui.Button):
    def __init__(self, label_text: str, style: discord.ButtonStyle, custom_id: str):
        super().__init__(label=label_text, style=style, custom_id=custom_id)

    async def callback(self, interaction: discord.Interaction):
        if self.custom_id == "rules_public":
            await interaction.response.edit_message(embed=public_chat_rules_embed(), view=RulesView())
        elif self.custom_id == "rules_kick":
            await interaction.response.edit_message(embed=kick_chat_rules_embed(), view=RulesView())
        elif self.custom_id == "rules_back":
            await interaction.response.edit_message(embed=rules_main_embed(), view=RulesView())

class RulesView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=300)
        self.add_item(RulesButton("Public Chat Rules", discord.ButtonStyle.primary, "rules_public"))
        self.add_item(RulesButton("Kick Chat Rules", discord.ButtonStyle.primary, "rules_kick"))
        self.add_item(discord.ui.Button(label="Discord Terms of Service", style=discord.ButtonStyle.link, url="https://discord.com/terms"))
        self.add_item(discord.ui.Button(label="Discord Community Guidelines", style=discord.ButtonStyle.link, url="https://discord.com/guidelines"))
        self.add_item(RulesButton("Back", discord.ButtonStyle.danger, "rules_back"))
        self.add_item(discord.ui.Button(label="القوانين تشمل قوانين السيرفر أيضًا", style=discord.ButtonStyle.secondary, disabled=True))
        self.add_item(discord.ui.Button(label="ما يلفظ من قول إلا لديه رقيب عتيد", style=discord.ButtonStyle.danger, disabled=True))

# ==========================================================
# ROLES
# ==========================================================
class RoleToggleButton(discord.ui.Button):
    def __init__(self, label: str, role_id: int):
        super().__init__(label=label, style=discord.ButtonStyle.secondary, custom_id=f"toggle_role_{role_id}")
        self.role_id = role_id

    async def callback(self, interaction: discord.Interaction):
        if not isinstance(interaction.user, discord.Member):
            await interaction.response.send_message("Members only.", ephemeral=True)
            return

        role = interaction.guild.get_role(self.role_id) if interaction.guild else None
        if role is None:
            await interaction.response.send_message("Role not found.", ephemeral=True)
            return

        try:
            if role in interaction.user.roles:
                await interaction.user.remove_roles(role, reason="Notification role toggle")
                await interaction.response.send_message(f"Removed role: {role.mention}", ephemeral=True)
            else:
                await interaction.user.add_roles(role, reason="Notification role toggle")
                await interaction.response.send_message(f"Added role: {role.mention}", ephemeral=True)
        except Exception as e:
            await interaction.response.send_message(f"Error: {e}", ephemeral=True)

class AddAllRolesButton(discord.ui.Button):
    def __init__(self):
        super().__init__(label="Get All Roles", style=discord.ButtonStyle.primary, custom_id="roles_add_all")

    async def callback(self, interaction: discord.Interaction):
        if not isinstance(interaction.user, discord.Member):
            await interaction.response.send_message("Members only.", ephemeral=True)
            return

        role_ids = [TURKI_LIVE_ROLE_ID, AJR_ROLE_ID, HYPESQUAD_EVENTS_ROLE_ID]
        roles = [interaction.guild.get_role(rid) for rid in role_ids if interaction.guild]
        roles = [r for r in roles if r is not None]
        try:
            await interaction.user.add_roles(*roles, reason="Add all notification roles")
            await interaction.response.send_message("All notification roles have been added.", ephemeral=True)
        except Exception as e:
            await interaction.response.send_message(f"Error: {e}", ephemeral=True)

class RemoveAllRolesButton(discord.ui.Button):
    def __init__(self):
        super().__init__(label="Remove All Roles", style=discord.ButtonStyle.danger, custom_id="roles_remove_all")

    async def callback(self, interaction: discord.Interaction):
        if not isinstance(interaction.user, discord.Member):
            await interaction.response.send_message("Members only.", ephemeral=True)
            return

        role_ids = [TURKI_LIVE_ROLE_ID, AJR_ROLE_ID, HYPESQUAD_EVENTS_ROLE_ID]
        roles = [interaction.guild.get_role(rid) for rid in role_ids if interaction.guild]
        roles = [r for r in roles if r is not None]
        try:
            await interaction.user.remove_roles(*roles, reason="Remove all notification roles")
            await interaction.response.send_message("All notification roles have been removed.", ephemeral=True)
        except Exception as e:
            await interaction.response.send_message(f"Error: {e}", ephemeral=True)

class RolesView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=300)
        self.add_item(RoleToggleButton("Turki Live", TURKI_LIVE_ROLE_ID))
        self.add_item(RoleToggleButton("Hypesquad Events", HYPESQUAD_EVENTS_ROLE_ID))
        self.add_item(RoleToggleButton("Ajr", AJR_ROLE_ID))
        self.add_item(AddAllRolesButton())
        self.add_item(RemoveAllRolesButton())

# ==========================================================
# SOCIAL MEDIA
# ==========================================================
class SocialMediaView(discord.ui.View):
    def __init__(self, guild: discord.Guild):
        super().__init__(timeout=300)
        self.add_item(discord.ui.Button(label="YouTube", style=discord.ButtonStyle.link, url=YOUTUBE_URL, emoji=get_guild_emoji(guild, YOUTUBE_EMOJI_ID, "▶️")))
        self.add_item(discord.ui.Button(label="Kick", style=discord.ButtonStyle.link, url=KICK_URL, emoji=get_guild_emoji(guild, KICK_EMOJI_ID, "🟢")))
        self.add_item(discord.ui.Button(label="X", style=discord.ButtonStyle.link, url=X_URL, emoji=get_guild_emoji(guild, X_EMOJI_ID, "🐦")))
        self.add_item(discord.ui.Button(label="Instagram", style=discord.ButtonStyle.link, url=INSTAGRAM_URL, emoji=get_guild_emoji(guild, INSTAGRAM_EMOJI_ID, "📸")))
        self.add_item(discord.ui.Button(label="SnapChat", style=discord.ButtonStyle.link, url=SNAPCHAT_URL, emoji=get_guild_emoji(guild, SNAPCHAT_EMOJI_ID, "👻")))
        self.add_item(discord.ui.Button(label="WhatsApp", style=discord.ButtonStyle.link, url=WHATSAPP_URL, emoji=get_guild_emoji(guild, WHATSAPP_EMOJI_ID, "💬")))

# ==========================================================
# SERVER PANEL
# ==========================================================
class ServerRulesButton(discord.ui.Button):
    def __init__(self):
        super().__init__(label="Server Rules", style=discord.ButtonStyle.primary, emoji="📜", row=0, custom_id="server_rules_btn")

    async def callback(self, interaction: discord.Interaction):
        await interaction.response.send_message(embed=rules_main_embed(), view=RulesView(), ephemeral=True)

class ReadInformationButton(discord.ui.Button):
    def __init__(self):
        super().__init__(label="Read Information", style=discord.ButtonStyle.secondary, emoji="🗺️", row=0, custom_id="read_info_btn")

    async def callback(self, interaction: discord.Interaction):
        text = (
            "كبداية لك في سيرفر تحتاج تتعرف على أقسام السيرفر والأنظمة والقوانين الموجودة ، TurkixG1 حياك الله في سيرفر تركي\n"
            "لمعرفة القوانين السيرفر وشرح الأقسام والرولات ونبذة عن سيرفر\n"
            "الرجاء الضغط على الزر Read Information\n\n"
            "لمعرفة النظام التفاعل الموجود في السيرفر والمميزات الخاصة بها\n"
            "تقدر عن طريق النظام التفاعل أخذ رولات تكسب فيها بعض المميزات مثل : إرسال الصور ، إرسال الايموجيات ، إرسال الصور ، للمزيد من المعلومات\n"
            f"تفضل اذهب إلى الروم {mention_channel(LEVEL_INFO_CHANNEL_ID)}\n\n"
            "لديك مشكلة ، استفسار ، تقديم شكوى على شخص ، فتح كلان\n"
            f"تفضل اذهب إلى الروم {mention_channel(TICKET_PANEL_CHANNEL_ID)} ، سوف يكون معك فريق الإدارة بالتذكرة المدرب باحترافية والإجابة عن أسئلتكم بدقة \n\n"
            "هكذا أنت على علم بالملاحظات المهمة والتي سوف تساعدك على خوض تجربة ورحلة ممتعة في السيرفر ، رحلة سعيدة يا أسطورة"
        )
        await interaction.response.send_message(text, ephemeral=True)

class RolesOpenButton(discord.ui.Button):
    def __init__(self):
        super().__init__(label="Roles", style=discord.ButtonStyle.secondary, emoji="⭐", row=0, custom_id="roles_open_btn")

    async def callback(self, interaction: discord.Interaction):
        await interaction.response.send_message(embed=notification_roles_embed(), view=RolesView(), ephemeral=True)

class SocialMediaButton(discord.ui.Button):
    def __init__(self):
        super().__init__(label="Social Media", style=discord.ButtonStyle.success, emoji="🌐", row=1, custom_id="social_media_btn")

    async def callback(self, interaction: discord.Interaction):
        await interaction.response.send_message(embed=social_media_embed(), view=SocialMediaView(interaction.guild), ephemeral=True)

class NewButton(discord.ui.Button):
    def __init__(self):
        super().__init__(label="New?", style=discord.ButtonStyle.secondary, emoji="🍀", row=1, custom_id="new_btn")

    async def callback(self, interaction: discord.Interaction):
        content = (
            "كبداية لك في السيرفر تحتاج تتعرف على أقسام السيرفر والأنظمة والقوانين الموجودة، حياك الله في سيرفر تركي\n\n"
            "لمعرفة قوانين السيرفر وشرح الأقسام والرولات ونبذة عن السيرفر\n"
            "الرجاء الضغط على زر Read Information\n\n"
            "لمعرفة نظام التفاعل الموجود في السيرفر والمميزات الخاصة به\n"
            "تقدر من خلال نظام التفاعل أخذ رولات تكسب فيها بعض المميزات مثل: إرسال الصور، الإيموجيات وغيرها\n"
            f"للمزيد من المعلومات توجه إلى الروم:\n{mention_channel(LEVEL_INFO_CHANNEL_ID)}\n\n"
            "لديك مشكلة، استفسار، تقديم شكوى على شخص، أو فتح كلان\n"
            f"تفضل اذهب إلى الروم:\n{mention_channel(TICKET_PANEL_CHANNEL_ID)}\n"
            "وسيكون معك فريق الإدارة بالتذكرة للرد عليك بكل احترافية\n\n"
            "هكذا تكون على علم بالملاحظات المهمة والتي ستساعدك على خوض تجربة ممتعة في السيرفر\n"
            "رحلة سعيدة يا أسطورة 🌟"
        )
        await interaction.response.send_message(content, ephemeral=True)

class ApplyButton(discord.ui.Button):
    def __init__(self):
        super().__init__(label="Apply", style=discord.ButtonStyle.danger, emoji="📝", row=1, custom_id="apply_btn")

    async def callback(self, interaction: discord.Interaction):
        embed = discord.Embed(color=PURPLE)
        embed.set_image(url=APPLY_MAIN_IMAGE)
        await interaction.response.send_message(embed=embed, view=ApplyMainView(), ephemeral=True)

class ServerPanelView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(ServerRulesButton())
        self.add_item(ReadInformationButton())
        self.add_item(RolesOpenButton())
        self.add_item(SocialMediaButton())
        self.add_item(NewButton())
        self.add_item(ApplyButton())

# ==========================================================
# ABSENCE SYSTEM
# ==========================================================
class AbsenceActionView(discord.ui.View):
    def __init__(self, request_id: str):
        super().__init__(timeout=None)
        self.add_item(AbsenceExtendButton(request_id))
        self.add_item(AbsenceReturnButton(request_id))
        self.add_item(AbsenceCancelButton(request_id))

class AbsenceExtendButton(discord.ui.Button):
    def __init__(self, request_id: str):
        super().__init__(label="تمديد الإجازة", emoji="🟡", style=discord.ButtonStyle.secondary, custom_id=f"absence_extend_{request_id}")
        self.request_id = request_id

    async def callback(self, interaction: discord.Interaction):
        data = absence_store.get(self.request_id)
        if not data or interaction.user.id != data["user_id"]:
            await interaction.response.send_message("لا يمكنك استخدام هذا الزر.", ephemeral=True)
            return

        if data.get("status") != "approved":
            await interaction.response.send_message("لا يمكنك طلب تمديد قبل قبول الإجازة.", ephemeral=True)
            return

        await interaction.response.send_modal(AbsenceExtendModal(self.request_id))

class AbsenceReturnButton(discord.ui.Button):
    def __init__(self, request_id: str):
        super().__init__(label="عودة من الإجازة", emoji="📌", style=discord.ButtonStyle.primary, custom_id=f"absence_return_{request_id}")
        self.request_id = request_id

    async def callback(self, interaction: discord.Interaction):
        data = absence_store.get(self.request_id)
        if not data or interaction.user.id != data["user_id"]:
            await interaction.response.send_message("لا يمكنك استخدام هذا الزر.", ephemeral=True)
            return

        if data.get("status") != "approved":
            await interaction.response.send_message("الطلب غير مقبول بعد.", ephemeral=True)
            return

        channel = await get_request_channel()
        if channel is None:
            await interaction.response.send_message("تعذر العثور على روم الطلبات.", ephemeral=True)
            return

        await channel.send(
            f"{mention_user(data['user_id'])} عاد بعد اجازة استمرت من {data['start_date']} إلى {data['end_date']}"
        )

        data["status"] = "returned"
        absence_store[self.request_id] = data
        save_json(ABSENCE_STORE_FILE, absence_store)

        disable_view(self.view)
        await interaction.response.edit_message(view=self.view)
        await interaction.followup.send("تم تسجيل عودتك بنجاح 👑", ephemeral=True)

class AbsenceCancelButton(discord.ui.Button):
    def __init__(self, request_id: str):
        super().__init__(label="إلغاء الطلب", emoji="⛔", style=discord.ButtonStyle.danger, custom_id=f"absence_cancel_{request_id}")
        self.request_id = request_id

    async def callback(self, interaction: discord.Interaction):
        data = absence_store.get(self.request_id)
        if not data or interaction.user.id != data["user_id"]:
            await interaction.response.send_message("لا يمكنك استخدام هذا الزر.", ephemeral=True)
            return

        channel = await get_request_channel()
        if channel and data.get("message_id"):
            try:
                msg = await channel.fetch_message(data["message_id"])
                await msg.delete()
            except Exception:
                pass

        absence_store.pop(self.request_id, None)
        save_json(ABSENCE_STORE_FILE, absence_store)

        disable_view(self.view)
        await interaction.response.edit_message(view=self.view)
        await interaction.followup.send("تم إلغاء طلب الإجازة بنجاح ⛔", ephemeral=True)

class AbsenceApprovalView(discord.ui.View):
    def __init__(self, request_id: str, user_id: int):
        super().__init__(timeout=None)
        self.add_item(AbsenceApproveButton(request_id, user_id))
        self.add_item(AbsenceRejectButton(request_id, user_id))

class AbsenceApproveButton(discord.ui.Button):
    def __init__(self, request_id: str, user_id: int):
        super().__init__(label="قبول", emoji="✅", style=discord.ButtonStyle.success, custom_id=f"absence_approve_{request_id}")
        self.request_id = request_id
        self.user_id = user_id

    async def callback(self, interaction: discord.Interaction):
        if not isinstance(interaction.user, discord.Member) or not is_support_staff(interaction.user):
            await interaction.response.send_message(embed=permission_denied_embed(), ephemeral=True)
            return

        data = absence_store.get(self.request_id)
        if not data:
            await interaction.response.send_message("الطلب غير موجود.", ephemeral=True)
            return

        member = interaction.guild.get_member(self.user_id) if interaction.guild else None
        if member:
            await safe_dm(
                member,
                content=(
                    "مرحبًا،\n"
                    "تمت الموافقة على طلب الغياب الخاص بك بنجاح. ✅\n\n"
                    f"📅 بداية الغياب: {data['start_date']}\n"
                    f"📅 نهاية الغياب: {data['end_date']}\n\n"
                    "نتمنى لك التوفيق، وننتظرك بعد انتهاء المدة المحددة. 🤍"
                ),
                view=AbsenceActionView(self.request_id),
            )

        data["status"] = "approved"
        absence_store[self.request_id] = data
        save_json(ABSENCE_STORE_FILE, absence_store)

        disable_view(self.view)

        embed = interaction.message.embeds[0]
        embed.set_field_at(len(embed.fields) - 1, name="الحالة", value="تمت الموافقة", inline=False)
        await interaction.response.edit_message(embed=embed, view=self.view)

class AbsenceRejectButton(discord.ui.Button):
    def __init__(self, request_id: str, user_id: int):
        super().__init__(label="رفض", emoji="❌", style=discord.ButtonStyle.danger, custom_id=f"absence_reject_{request_id}")
        self.request_id = request_id
        self.user_id = user_id

    async def callback(self, interaction: discord.Interaction):
        if not isinstance(interaction.user, discord.Member) or not is_support_staff(interaction.user):
            await interaction.response.send_message(embed=permission_denied_embed(), ephemeral=True)
            return

        data = absence_store.get(self.request_id)
        if not data:
            await interaction.response.send_message("الطلب غير موجود.", ephemeral=True)
            return

        member = interaction.guild.get_member(self.user_id) if interaction.guild else None
        if member:
            await safe_dm(
                member,
                content=(
                    "مرحبًا،\n"
                    "نعتذر منك، تم رفض طلب الغياب الخاص بك في الوقت الحالي. ❌\n\n"
                    "قد يكون السبب نقص المعلومات أو حاجة الإدارة لتواجدك خلال هذه الفترة.\n"
                    "يرجى التواصل مع الإدارة عند الحاجة. 🤍"
                ),
            )

        data["status"] = "rejected"
        absence_store[self.request_id] = data
        save_json(ABSENCE_STORE_FILE, absence_store)

        disable_view(self.view)

        embed = interaction.message.embeds[0]
        embed.set_field_at(len(embed.fields) - 1, name="الحالة", value="مرفوض", inline=False)
        await interaction.response.edit_message(embed=embed, view=self.view)

class AbsenceExtendDecisionView(discord.ui.View):
    def __init__(self, request_id: str, user_id: int):
        super().__init__(timeout=None)
        self.add_item(AbsenceExtendApproveButton(request_id, user_id))
        self.add_item(AbsenceExtendRejectButton(request_id, user_id))

class AbsenceExtendApproveButton(discord.ui.Button):
    def __init__(self, request_id: str, user_id: int):
        super().__init__(label="قبول", emoji="✅", style=discord.ButtonStyle.success, custom_id=f"absence_extend_approve_{request_id}")
        self.request_id = request_id
        self.user_id = user_id

    async def callback(self, interaction: discord.Interaction):
        if not isinstance(interaction.user, discord.Member) or not is_support_staff(interaction.user):
            await interaction.response.send_message(embed=permission_denied_embed(), ephemeral=True)
            return

        data = absence_store.get(self.request_id)
        if not data:
            await interaction.response.send_message("الطلب غير موجود.", ephemeral=True)
            return

        member = interaction.guild.get_member(self.user_id) if interaction.guild else None
        if member:
            await safe_dm(
                member,
                content=(
                    "مرحبًا،\n"
                    "تمت الموافقة على تمديد فترة الغياب الخاصة بك. 🟡\n\n"
                    f"📅 تاريخ النهاية الجديد: {data['end_date']}\n\n"
                    "نتمنى لك التوفيق، ونراك قريبًا. 🤍"
                ),
                view=AbsenceActionView(self.request_id),
            )

        disable_view(self.view)
        embed = interaction.message.embeds[0]
        embed.set_field_at(len(embed.fields) - 1, name="الحالة", value="تمت الموافقة على التمديد", inline=False)
        await interaction.response.edit_message(embed=embed, view=self.view)

class AbsenceExtendRejectButton(discord.ui.Button):
    def __init__(self, request_id: str, user_id: int):
        super().__init__(label="رفض", emoji="❌", style=discord.ButtonStyle.danger, custom_id=f"absence_extend_reject_{request_id}")
        self.request_id = request_id
        self.user_id = user_id

    async def callback(self, interaction: discord.Interaction):
        if not isinstance(interaction.user, discord.Member) or not is_support_staff(interaction.user):
            await interaction.response.send_message(embed=permission_denied_embed(), ephemeral=True)
            return

        member = interaction.guild.get_member(self.user_id) if interaction.guild else None
        if member:
            await safe_dm(member, content="مرحبًا،\nتم رفض طلب تمديد الإجازة الخاص بك ❌")

        disable_view(self.view)
        embed = interaction.message.embeds[0]
        embed.set_field_at(len(embed.fields) - 1, name="الحالة", value="تم رفض التمديد", inline=False)
        await interaction.response.edit_message(embed=embed, view=self.view)

class AbsenceRequestModal(discord.ui.Modal, title="طلب غياب"):
    def __init__(self):
        super().__init__()
        self.reason = discord.ui.TextInput(
            label="السبب",
            placeholder="اكتب سبب الغياب",
            required=True,
            style=discord.TextStyle.paragraph,
            max_length=500,
        )
        self.start_date = discord.ui.TextInput(
            label="تاريخ البداية",
            placeholder="مثال: 2026-04-16",
            required=True,
            max_length=50,
        )
        self.end_date = discord.ui.TextInput(
            label="تاريخ النهاية",
            placeholder="مثال: 2026-04-20",
            required=True,
            max_length=50,
        )
        self.add_item(self.reason)
        self.add_item(self.start_date)
        self.add_item(self.end_date)

    async def on_submit(self, interaction: discord.Interaction):
        request_id = str(discord.utils.time_snowflake(discord.utils.utcnow()))

        channel = await get_request_channel()
        if channel is None:
            await interaction.response.send_message("روم استقبال الطلبات غير موجود.", ephemeral=True)
            return

        embed = absence_request_embed(interaction.user, str(self.reason), str(self.start_date), str(self.end_date))
        msg = await channel.send(embed=embed, view=AbsenceApprovalView(request_id, interaction.user.id))

        absence_store[request_id] = {
            "user_id": interaction.user.id,
            "reason": str(self.reason),
            "start_date": str(self.start_date),
            "end_date": str(self.end_date),
            "status": "pending",
            "message_id": msg.id,
        }
        save_json(ABSENCE_STORE_FILE, absence_store)

        await interaction.response.send_message(
            "تم إرسال طلب الإجازة الخاص بك بنجاح ✅\nسيتم الرد عليك من قبل الإدارة العليا قريبًا.",
            ephemeral=True,
        )

        await safe_dm(
            interaction.user,
            content="تم ارسال طلبك سوف يتم الرد عليك من قبل الادارة العليا",
            view=AbsenceActionView(request_id),
        )

class AbsenceExtendModal(discord.ui.Modal, title="تمديد الإجازة"):
    def __init__(self, request_id: str):
        super().__init__()
        self.request_id = request_id
        self.new_end = discord.ui.TextInput(
            label="تاريخ النهاية الجديد",
            placeholder="مثال: 2026-04-25",
            required=True,
            max_length=50,
        )
        self.reason = discord.ui.TextInput(
            label="سبب التمديد",
            placeholder="اكتب السبب",
            required=True,
            style=discord.TextStyle.paragraph,
            max_length=400,
        )
        self.add_item(self.new_end)
        self.add_item(self.reason)

    async def on_submit(self, interaction: discord.Interaction):
        data = absence_store.get(self.request_id)
        if not data:
            await interaction.response.send_message("الطلب غير موجود.", ephemeral=True)
            return

        old_end = data["end_date"]
        data["end_date"] = str(self.new_end)
        absence_store[self.request_id] = data
        save_json(ABSENCE_STORE_FILE, absence_store)

        channel = await get_request_channel()
        if channel is None:
            await interaction.response.send_message("روم الطلبات غير موجود.", ephemeral=True)
            return

        embed = absence_extend_embed(mention_user(data["user_id"]), data["user_id"], old_end, str(self.new_end), str(self.reason))
        await channel.send(embed=embed, view=AbsenceExtendDecisionView(self.request_id, data["user_id"]))
        await interaction.response.send_message("تم إرسال طلب تمديد الإجازة للإدارة العليا.", ephemeral=True)

class AbsencePanelButton(discord.ui.Button):
    def __init__(self):
        super().__init__(label="طلب غياب", style=discord.ButtonStyle.primary, emoji="📝", custom_id="absence_request_open")

    async def callback(self, interaction: discord.Interaction):
        await interaction.response.send_modal(AbsenceRequestModal())

class AbsencePanelView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(AbsencePanelButton())

# ==========================================================
# PANEL DEPLOY
# ==========================================================
async def ensure_panel(channel_id: int, key: str, embed: discord.Embed, view: discord.ui.View) -> None:
    channel = await get_panel_channel(channel_id)
    if channel is None:
        return

    existing_id = panel_store.get(key)
    if existing_id:
        try:
            msg = await channel.fetch_message(existing_id)
            await msg.edit(embed=embed, view=view)
            return
        except Exception:
            pass

    msg = await channel.send(embed=embed, view=view)
    panel_store[key] = msg.id
    save_json(PANEL_STORE_FILE, panel_store)

async def register_persistent_views() -> None:
    bot.add_view(TicketMainPanelView())
    bot.add_view(ServerPanelView())
    bot.add_view(AbsencePanelView())
    bot.add_view(ApplyMainView())

    for ticket_channel_id in list(tickets_store.keys()):
        bot.add_view(TicketControlsView(int(ticket_channel_id)))

    for suggestion_id, data in suggestions_store.items():
        disabled = data.get("status") in ("accepted", "rejected")
        bot.add_view(SuggestionView(suggestion_id, disabled=disabled))

    for request_id, data in absence_store.items():
        bot.add_view(AbsenceActionView(request_id))
        if data.get("status") == "pending":
            bot.add_view(AbsenceApprovalView(request_id, data["user_id"]))

# ==========================================================
# EVENTS
# ==========================================================
@bot.event
async def on_ready():
    await register_persistent_views()

    await ensure_panel(TICKET_PANEL_CHANNEL_ID, "ticket_main_panel", ticket_panel_embed(), TicketMainPanelView())
    await ensure_panel(SERVER_PANEL_CHANNEL_ID, "server_main_panel", server_panel_embed(), ServerPanelView())
    await ensure_panel(ABSENCE_PANEL_CHANNEL_ID, "absence_main_panel", absence_panel_embed(), AbsencePanelView())

    await assign_default_roles_to_all_members()

    guild = discord.Object(id=GUILD_ID)
    try:
        synced = await bot.tree.sync(guild=guild)
        logging.info("Synced %s guild slash command(s).", len(synced))
    except Exception as e:
        logging.error("Slash sync error: %s", e)

    logging.info("Logged in as %s", bot.user)

@bot.event
async def on_member_join(member: discord.Member):
    channel = member.guild.get_channel(WELCOME_CHANNEL_ID)
    if isinstance(channel, discord.TextChannel):
        await channel.send(embed=welcome_embed(member))

    await assign_default_roles_to_member(member)

@bot.event
async def on_message(message: discord.Message):
    if message.author.bot or message.guild is None:
        return

    content_lower = message.content.lower()

    if "السلام عليكم" in content_lower:
        emoji = get_guild_emoji(message.guild, WA_ALAYKUM_EMOJI_ID, "🌹")
        await message.channel.send(f"وعليكم السلام ورحمة الله وبركاته {emoji}")

    elif "برب" in content_lower:
        emoji = get_guild_emoji(message.guild, BRB_EMOJI_ID, "⏳")
        await message.channel.send(f"تيت لا تتأخر {emoji}")

    if message.channel.id == SUGGESTION_CHANNEL_ID and not message.content.startswith("!"):
        suggestion_text = message.content.strip()
        if not suggestion_text:
            try:
                await message.delete()
            except Exception:
                pass
            return

        try:
            await message.delete()
        except Exception:
            pass

        suggestion_id = str(discord.utils.time_snowflake(discord.utils.utcnow()))
        embed = suggestion_embed(suggestion_text, message.author)
        view = SuggestionView(suggestion_id, disabled=False)

        original_msg = await message.channel.send(embed=embed, view=view)

        mirror_msg_id = None
        mirror_channel = message.guild.get_channel(SUGGESTION_MIRROR_CHANNEL_ID)
        if isinstance(mirror_channel, discord.TextChannel):
            await mirror_channel.send(mention_channel(SUGGESTION_CHANNEL_ID))
            mirror_msg = await mirror_channel.send(embed=embed, view=view)
            mirror_msg_id = mirror_msg.id

        suggestions_store[suggestion_id] = {
            "author_id": message.author.id,
            "text": suggestion_text,
            "status": "pending",
            "upvotes": {},
            "downvotes": {},
            "messages": [
                {"channel_id": message.channel.id, "message_id": original_msg.id},
                *([{"channel_id": SUGGESTION_MIRROR_CHANNEL_ID, "message_id": mirror_msg_id}] if mirror_msg_id else []),
            ],
        }
        save_json(SUGGESTION_STORE_FILE, suggestions_store)
        return

    await bot.process_commands(message)

# ==========================================================
# COMMANDS
# ==========================================================
@bot.command(name="say")
async def say_command(ctx: commands.Context, channel: Optional[discord.TextChannel] = None, *, text: Optional[str] = None):
    if not isinstance(ctx.author, discord.Member) or not is_support_staff(ctx.author):
        return

    if channel is None or not text:
        await ctx.reply("Usage: !say #channel your message", delete_after=10)
        return

    try:
        await channel.send(text)
        try:
            await ctx.message.delete()
        except Exception:
            pass

        confirm = await ctx.send("تم الإرسال بنجاح ✅")
        await asyncio.sleep(5)
        try:
            await confirm.delete()
        except Exception:
            pass

    except Exception:
        fail = await ctx.send("فشل الإرسال ❌")
        await asyncio.sleep(5)
        try:
            await fail.delete()
        except Exception:
            pass

@bot.tree.command(name="say", description="Send a message to a selected channel.", guild=discord.Object(id=GUILD_ID))
@app_commands.describe(channel="الروم", message="الرسالة")
async def slash_say(interaction: discord.Interaction, channel: discord.TextChannel, message: str):
    if not isinstance(interaction.user, discord.Member) or not is_support_staff(interaction.user):
        await interaction.response.send_message(embed=permission_denied_embed(), ephemeral=True)
        return

    try:
        await channel.send(message)
        await interaction.response.send_message("تم الإرسال بنجاح ✅", ephemeral=True)
    except Exception:
        await interaction.response.send_message("فشل الإرسال ❌", ephemeral=True)

@bot.tree.command(name="setup_panels", description="Refresh all main panels.", guild=discord.Object(id=GUILD_ID))
async def setup_panels(interaction: discord.Interaction):
    if not isinstance(interaction.user, discord.Member) or not is_support_staff(interaction.user):
        await interaction.response.send_message(embed=permission_denied_embed(), ephemeral=True)
        return

    await ensure_panel(TICKET_PANEL_CHANNEL_ID, "ticket_main_panel", ticket_panel_embed(), TicketMainPanelView())
    await ensure_panel(SERVER_PANEL_CHANNEL_ID, "server_main_panel", server_panel_embed(), ServerPanelView())
    await ensure_panel(ABSENCE_PANEL_CHANNEL_ID, "absence_main_panel", absence_panel_embed(), AbsencePanelView())

    await interaction.response.send_message("Panels refreshed successfully.", ephemeral=True)

# ==========================================================
# RUN
# ==========================================================
if __name__ == "__main__":
    if not TOKEN:
        raise RuntimeError("DISCORD_TOKEN environment variable is missing.")
    bot.run(TOKEN)