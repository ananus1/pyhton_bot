import discord
from discord.ext import commands
from logic import DB_Manager
from config import DATABASE, TOKEN

intents = discord.Intents.default()
intents.messages = True
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)
manager = DB_Manager(DATABASE)

# Kullanıcıyı karşılama
@bot.event
async def on_ready():
    print(f'Bot hazır! {bot.user} olarak giriş yapıldı.')

@bot.command(name='start')
async def start_command(ctx):
    await ctx.send("Merhaba! Ben bir proje yöneticisi botuyum.\nProjelerinizi ve onlara dair tüm bilgileri saklamanıza yardımcı olacağım! =)")
    await info(ctx)

# Kullanılabilir komutları gösterme
@bot.command(name='info')
async def info(ctx):
    embed = discord.Embed(
        title="Portföy Botu | Komutlar",
        description="Projelerini Discord üzerinden yönet!",
        color=discord.Color.blue()
    )
    embed.add_field(name="Proje yönetimi", value="`!new_project` — Proje ekle\n`!projects` — Projeleri listele\n`!update_projects` — Proje güncelle\n`!delete` — Proje sil", inline=False)
    embed.add_field(name="Portföy bilgileri", value="`!skills` — Beceri ekle\n`!detail proje_adı` — Proje ayrıntıları\n`!stats` — Portföy özeti", inline=False)
    await ctx.send(embed=embed)

	# Yeni proje oluşturma
@bot.command(name='new_project')
async def new_project(ctx):
    await ctx.send("Lütfen projenin adını girin!")

    def check(msg):
        return msg.author == ctx.author and msg.channel == ctx.channel

    name = await bot.wait_for('message', check=check, timeout=60)
    data = [ctx.author.id, name.content]
    await ctx.send("Lütfen projeye ait bağlantıyı gönderin!")
    link = await bot.wait_for('message', check=check, timeout=60)
    data.append(link.content)

    statuses = [x[0] for x in manager.get_statuses()]
    await ctx.send("Lütfen projenin mevcut durumunu girin!", delete_after=60.0)
    await ctx.send("\n".join(statuses), delete_after=60.0)
    
    status = await bot.wait_for('message', check=check, timeout=60)
    if status.content not in statuses:
        await ctx.send("Seçtiğiniz durum listede bulunmuyor. Lütfen tekrar deneyin!", delete_after=60.0)
        return

    status_id = manager.get_status_id(status.content)
    data.append(status_id)
    manager.insert_project([tuple(data)])
    await ctx.send("Proje kaydedildi")

	# Projeyi veri tabanına kaydetme
@bot.command(name='projects')
async def get_projects(ctx):
    user_id = ctx.author.id
    projects = manager.get_projects(user_id)
    if projects:
        text = "\n".join([f"Project name: {x[2]} \nLink: {x[4]}\n" for x in projects])
        await ctx.send(text)
    else:
        await ctx.send('Henüz herhangi bir projeniz yok!\nBir tane eklemeyi düşünün! !new_project komutunu kullanabilirsiniz.')

@bot.command(name='skills')
async def skills(ctx):
    user_id = ctx.author.id
    projects = manager.get_projects(user_id)
    if projects:
        projects = [x[2] for x in projects]
        await ctx.send('Bir beceri eklemek istediğiniz projeyi seçin')
        await ctx.send("\n".join(projects))

        def check(msg):
            return msg.author == ctx.author and msg.channel == ctx.channel

        project_name = await bot.wait_for('message', check=check, timeout=60)
        if project_name.content not in projects:
            await ctx.send('Bu projeye sahip değilsiniz, lütfen tekrar deneyin! Beceri eklemek istediğiniz projeyi seçin')
            return

        skills = [x[1] for x in manager.get_skills()]
        await ctx.send('Bir beceri seçin')
        await ctx.send("\n".join(skills))

        skill = await bot.wait_for('message', check=check, timeout=60)
        if skill.content not in skills:
            await ctx.send('Görünüşe göre seçtiğiniz beceri listede yok! Lütfen tekrar deneyin! Bir beceri seçin')
            return

        manager.insert_skill(user_id, project_name.content, skill.content)
        await ctx.send(f'{skill.content} becerisi {project_name.content} projesine eklendi')
    else:
        await ctx.send('Henüz herhangi bir projeniz yok!\nBir tane eklemeyi düşünün! !new_project komutunu kullanabilirsiniz.')

@bot.command(name='delete')
async def delete_project(ctx):
    user_id = ctx.author.id
    projects = manager.get_projects(user_id)
    if projects:
        projects = [x[2] for x in projects]
        await ctx.send("Silmek istediğiniz projeyi seçin")
        await ctx.send("\n".join(projects))

        def check(msg):
            return msg.author == ctx.author and msg.channel == ctx.channel

        project_name = await bot.wait_for('message', check=check, timeout=60)
        if project_name.content not in projects:
            await ctx.send('Bu projeye sahip değilsiniz, lütfen tekrar deneyin!')
            return

        project_id = manager.get_project_id(project_name.content, user_id)
        manager.delete_project(user_id, project_id)
        await ctx.send(f'{project_name.content} projesi veri tabanından silindi!')
    else:
        await ctx.send('Henüz herhangi bir projeniz yok!\nBir tane eklemeyi düşünün! !new_project komutunu kullanabilirsiniz.')

@bot.command(name='update_projects')
async def update_projects(ctx):
    user_id = ctx.author.id
    projects = manager.get_projects(user_id)
    if projects:
        projects = [x[2] for x in projects]
        await ctx.send("Güncellemek istediğiniz projeyi seçin")
        await ctx.send("\n".join(projects))

        def check(msg):
            return msg.author == ctx.author and msg.channel == ctx.channel

        project_name = await bot.wait_for('message', check=check, timeout=60)
        if project_name.content not in projects:
            await ctx.send("Bir hata oldu! Lütfen güncellemek istediğiniz projeyi tekrar seçin:")
            return

        await ctx.send("Projede neyi değiştirmek istersiniz?")
        attributes = {'Proje adı': 'project_name', 'Açıklama': 'description', 'Proje bağlantısı': 'url', 'Proje durumu': 'status_id'}
        await ctx.send("\n".join(attributes.keys()))

        attribute = await bot.wait_for('message', check=check, timeout=60)
        if attribute.content not in attributes:
            await ctx.send("Hata oluştu! Lütfen tekrar deneyin!")
            return

        if attribute.content == 'Proje durumu':
            statuses = manager.get_statuses()
            await ctx.send("Projeniz için yeni bir durum seçin")
            await ctx.send("\n".join([x[0] for x in statuses]))
            update_info = await bot.wait_for('message', check=check, timeout=60)
            if update_info.content not in [x[0] for x in statuses]:
                await ctx.send("Yanlış durum seçildi, lütfen tekrar deneyin!")
                return
            update_info = manager.get_status_id(update_info.content)
        else:
            await ctx.send(f"{attribute.content} için yeni bir değer girin")
            update_info = await bot.wait_for('message', check=check, timeout=60)
            update_info = update_info.content

        manager.update_projects(attributes[attribute.content], (update_info, project_name.content, user_id))
        await ctx.send("Tüm işlemler tamamlandı! Proje güncellendi!")
    else:
        await ctx.send('Henüz herhangi bir projeniz yok!\nBir tane eklemeyi düşünün! !new_project komutunu kullanabilirsiniz.')

@bot.command(name='detail')
async def project_detail(ctx, *, project_name: str):
    result = manager.get_project_info(ctx.author.id, project_name)
    if not result:
        await ctx.send("Bu isimde bir projeniz bulunamadı.")
        return
    name, description, url, status = result[0]
    embed = discord.Embed(title=name, description=description or "Açıklama eklenmemiş.", color=discord.Color.blue())
    embed.add_field(name="Durum", value=status, inline=False)
    embed.add_field(name="Bağlantı", value=url or "Bağlantı yok", inline=False)
    embed.add_field(name="Beceriler", value=manager.get_project_skills(project_name, ctx.author.id) or "Beceri eklenmemiş.", inline=False)
    await ctx.send(embed=embed)


@bot.command(name='stats')
async def portfolio_stats(ctx):
    projects = manager.get_projects(ctx.author.id)
    completed_id = manager.get_status_id("Tamamlandı")
    completed = sum(1 for project in projects if project[5] == completed_id)
    total = len(projects)
    percentage = completed / total * 100 if total else 0
    embed = discord.Embed(title="Portföy Özeti", color=discord.Color.green())
    embed.add_field(name="Toplam proje", value=str(total))
    embed.add_field(name="Tamamlanan", value=str(completed))
    embed.add_field(name="Tamamlanma oranı", value=f"%{percentage:.1f}", inline=False)
    await ctx.send(embed=embed)


@bot.event
async def on_command_error(ctx, error):
    original = getattr(error, 'original', error)
    if isinstance(original, TimeoutError):
        await ctx.send("Süre doldu. Komutu tekrar kullanabilirsiniz.")
    elif isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("Eksik bilgi. Örnek: `!detail Discord Botu`")
    elif isinstance(error, commands.CommandNotFound):
        await ctx.send("Komut bulunamadı. `!info` ile komutlara bakabilirsiniz.")
    else:
        raise error


if __name__ == '__main__':
    if not TOKEN:
        raise SystemExit("Discord bot tokenini DISCORD_TOKEN ortam değişkenine ekleyin.")
    manager.create_tables()
    manager.default_insert()
    bot.run(TOKEN)