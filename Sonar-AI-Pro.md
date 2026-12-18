# Sonar AI Pro

海岛奇兵声呐行动辅助工具（非官方）。手动标记命中、落空及击沉，计算推荐攻击位置。支持预设 1–13 关及自定义配置。无需 Root，不含自动闯关。

## 下载与使用

- [网页版 V4.0](Sonar_AI_Pro_V4.html)：下载 HTML 后用浏览器打开。
- [PWA V4.0](Sonar_AI_Pro_V4_PWA.zip)：解压并部署到 HTTPS 网站。
- 安卓 V4.5：完整发布包包含原生悬浮窗服务及 WebView 算法界面源码，尚无已验证 APK。

完整源码见 [发布包](Sonar_AI_Pro_GitHub_Release.zip)。以下部署说明适用于解压后的独立项目仓库。

## 在线网页版

仓库 Settings → Pages → Deploy from a branch → main → /docs → Save。部署成功后使用 GitHub 提供的网址。PWA 安装及离线缓存取决于浏览器支持。

## 安卓构建

在独立项目仓库中，将完整发布包解压后的全部文件上传到仓库根目录（包括隐藏的 .github）。在 Actions 中运行 Build APK，成功后下载 Artifacts 中的 ZIP 并解压 APK。也可使用 JDK 17、Android SDK 35、Gradle 8.9 执行 `gradle assembleDebug`。调试签名仅供测试。Android 8.0+，启动悬浮窗前需授权显示在其他应用上层。拖动标题栏移动，减号折叠，底部按钮调整透明度和宽度。

## 当前限制

安卓尚未实际编译及真机验证；悬浮窗键盘输入可能受限。概率采样为近似估计，未证明优于其他项目。网页和安卓算法目前为两份副本，更新时需同步。关卡配置需实战验证。

## 参考与授权

参考项目：https://github.com/a2778396472-ops/BoomBeachSonarDetection

本包暂未指定开源许可证。公开发布前请核对参考项目授权及素材权利，再选择适用许可证。非 Supercell 官方产品。
