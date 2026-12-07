浙北追雪雷达：GitHub Pages 部署包

1. GitHub 右上角 + > New repository，名称 snow-watch，选择 Public，Create repository。
2. 在仓库 Add file > Upload files，上传 index.html、update.py、README.txt，提交到 main。
3. 在仓库 Add file > Create new file，文件名输入 .github/workflows/weather.yml，粘贴包内同名文件的内容，Commit changes。
4. Settings > Actions > General > Workflow permissions，选择 Read and write permissions 并保存（若此选项可用）。
5. Actions > Update snow forecast > Run workflow，运行后查看是否成功生成 forecast.json。
6. Settings > Pages > Build and deployment > Source: Deploy from a branch > Branch: main / (root) > Save。
7. 等待 Pages 发布，仓库 Settings > Pages 将显示网站网址。

说明：GitHub Pages 的 Public 仓库内容对所有人公开。此版本不含个人邮箱或密码。
每日北京时间约07:15触发更新，GitHub 定时任务可能延迟。没有配置邮件发送，避免把邮箱密码暴露在公开仓库。
