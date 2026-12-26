import os, hashlib, gzip, bz2, time, email.utils

repo = r'C:\Users\Administrator\AppData\Local\Temp\siriai-repo-clone'

def meta(path):
    with open(path, 'rb') as f:
        b = f.read()
    return dict(size=len(b), md5=hashlib.md5(b).hexdigest(), sha1=hashlib.sha1(b).hexdigest(), sha256=hashlib.sha256(b).hexdigest())

app_rel = 'pool/main/c/com.siriai.app/SiriAIApp_1.2.1_iphoneos-arm.deb'
file_rel = 'pool/main/c/com.siriai.filescan/SiriAIFilePlugin_1.0.0_iphoneos-arm.deb'
sw_rel = 'pool/main/c/com.crimowa.stackedswitcher/StackedSwitcher_1.0.0_iphoneos-arm.deb'
app = meta(os.path.join(repo, app_rel))
fil = meta(os.path.join(repo, file_rel))
sw = meta(os.path.join(repo, sw_rel))

app_desc = ('Siri AI 独立应用（1.2.1）：支持多 AI 协议、思考过程实时展开、多对话与附件查看；Token 分组与分组设置；本地模型扩展为 feng-30m、TinyStories 15M/20M/260K/42M 五个可选小模型；'
            '思考等级按当前模型适配（仅服务器明确返回档位才使用，否则自动）；新增常见 AI API 错误自动识别与排错指南；默认系统提示词升级为英文并强化技能调用；'
            '修复打开应用技能误报不存在并支持模糊匹配；重做技能界面并支持用户自建 Skill；本地模型下尝试操作手机时弹窗拦截；优化设置页与模型思考页返回卡顿。')

sections = []
sections.append(f'''Package: com.siriai.app
Name: Siri AI
Version: 1.2.1
Architecture: iphoneos-arm
Description: {app_desc}
Homepage: https://criwoma.github.io/siriai-repo/
Maintainer: Siri AI
Author: Siri AI
Section: Applications
Depends: firmware (>= 7.0)
Installed-Size: 2157
Icon: https://criwoma.github.io/siriai-repo/icons/com.siriai.app.png
Filename: {app_rel}
Size: {app['size']}
MD5sum: {app['md5']}
SHA1: {app['sha1']}
SHA256: {app['sha256']}
''')
sections.append(f'''Package: com.siriai.filescan
Name: Siri AI 全盘文件插件
Version: 1.0.0
Architecture: iphoneos-arm
Description: Siri AI 的越狱全盘访问插件：安装后由 root 文件服务（/usr/libexec/siriai-filed）为 Siri AI 提供全盘目录扫描、浏览与删除能力；删除等危险操作仍受应用内审阅模式保护。
Homepage: https://criwoma.github.io/siriai-repo/
Maintainer: Siri AI
Author: Siri AI
Section: Tweaks
Depends: firmware (>= 7.0), mobilesubstrate
Installed-Size: 120
Icon: https://criwoma.github.io/siriai-repo/icons/com.siriai.app.png
Filename: {file_rel}
Size: {fil['size']}
MD5sum: {fil['md5']}
SHA1: {fil['sha1']}
SHA256: {fil['sha256']}
''')
sections.append(f'''Package: com.crimowa.stackedswitcher
Name: 堆叠后台
Version: 1.0.0
Architecture: iphoneos-arm
Description: 把 iOS 7 的应用切换器从平铺卡片改为 iOS 9 风格的堆叠卡片：卡片缩小并前后错叠，应用图标与名称移到卡片上方，隐藏原来的底部图标栏。安装后注销生效。
Homepage: https://criwoma.github.io/siriai-repo/
Maintainer: Crimowa
Author: Crimowa
Section: Tweaks
Depends: firmware (>= 7.0), mobilesubstrate
Installed-Size: 74
Filename: {sw_rel}
Size: {sw['size']}
MD5sum: {sw['md5']}
SHA1: {sw['sha1']}
SHA256: {sw['sha256']}
''')

packages = '\n'.join(sections)
with open(os.path.join(repo, 'Packages'), 'wb') as f:
    f.write(packages.encode('utf-8'))
with open(os.path.join(repo, 'Packages.gz'), 'wb') as f:
    f.write(gzip.compress(packages.encode('utf-8'), mtime=0))
with open(os.path.join(repo, 'Packages.bz2'), 'wb') as f:
    f.write(bz2.compress(packages.encode('utf-8')))

gzs = meta(os.path.join(repo, 'Packages.gz'))
bzs = meta(os.path.join(repo, 'Packages.bz2'))

gzs['file'] = 'Packages.gz'
bzs['file'] = 'Packages.bz2'
def line(kind, m): return f" {m[kind]} {m['size']} {m['file']}"
release = f'''Origin: Crimowa的源
Label: Crimowa的源
Suite: stable
Version: 1.2.1
Codename: ios
Architectures: iphoneos-arm
Components: main
Description: Crimowa的源 · Siri AI Cydia Repo
Homepage: https://criwoma.github.io/siriai-repo/
Icon: https://criwoma.github.io/siriai-repo/CydiaIcon.png
Date: {email.utils.formatdate(usegmt=True)}
MD5Sum:
 {app['md5']} {app['size']} {app_rel}
 {fil['md5']} {fil['size']} {file_rel}
 {sw['md5']} {sw['size']} {sw_rel}
''' + line('md5', gzs) + '\n' + line('md5', bzs) + '\nSHA1:\n' + line('sha1', gzs) + '\n' + line('sha1', bzs) + '\nSHA256:\n' + line('sha256', gzs) + '\n' + line('sha256', bzs) + '\n'
with open(os.path.join(repo, 'Release'), 'wb') as f:
    f.write(release.encode('utf-8'))

# index.html updates
p = os.path.join(repo, 'index.html')
s = open(p, encoding='utf-8').read()
s = s.replace('https://cdn.jsdelivr.net/gh/Criwoma/siriai-repo@gh-pages/', 'https://criwoma.github.io/siriai-repo/')
s = s.replace('当前版本 1.2.1。</p>', '当前版本 1.2.1，并包含新版「堆叠后台」插件。</p>')
s = s.replace('刷新后搜索 <b>Siri AI</b>，选择版本 1.2.1 安装。', '刷新后搜索 <b>Siri AI</b> 安装应用，或搜索 <b>堆叠后台</b> 安装 iOS 9 风格堆叠卡片插件。')
old_start = s.find('  <div class="card">\n    <h2>这一版更新</h2>')
old_end = s.find('  <p class="footer">', old_start)
newblock = '''  <div class="card">
    <h2>这一版更新</h2>
    <ul>
      <li>本地模型扩展到五个：<b>feng-30m</b>、<b>TinyStories 15M / 20M / 260K / 42M</b>，均可单独下载、切换和删除。</li>
      <li>思考强度按当前模型适配：只有服务器明确返回档位时使用服务器参数，否则使用「自动」。</li>
      <li>新增常见 AI API 错误自动识别：聊天报错时自动匹配原因并在下方给出可能解决办法，关于页提供完整指南。</li>
      <li>系统提示词默认改为英文并强化技能调用；修复「打开应用」误报不存在，支持模糊匹配已安装应用。</li>
      <li>重做技能界面并支持用户自建 Skill；使用本地模型时尝试操作手机会立即弹窗提示无法操作。</li>
      <li>新增越狱插件「<b>堆叠后台</b>」：把 iOS 7 平铺卡片后台改为 iOS 9 风格堆叠卡片。</li>
    </ul>
  </div>
'''
s = s[:old_start] + newblock + s[old_end:]
open(p, 'w', encoding='utf-8').write(s)
print('done', app['size'], sw['size'], len(packages))