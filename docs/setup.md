# 上线清单（网页点选版，不用敲命令）

你只需要提供两样东西：**Refuseless 邀请链接**和 **GitHub 账号**。
账号密码和任何 token 不要发给任何人、任何 AI；邀请链接本身可以公开。

## 五步上线

1. **注册 GitHub 账号**（已有跳过）：github.com 注册，邮箱验证。
2. **网页新建公开仓库**：右上角 + → New repository。仓库名填
   `cheap-uncensored-llm-api-prices`，选 **Public**，**不要**勾选自动生成
   README（避免和上传文件冲突）。建好后在仓库首页右侧 About 里填
   描述与 topics，文案见 [repo-names.md](repo-names.md)。
3. **填邀请链接**：打开压缩包里的 `config.json`，把
   `[我的邀请链接]` 换成你自己的 Refuseless 邀请链接，保存。
   （也可以把链接发给维护助手代填后再上传。）
4. **上传全部文件**：在新仓库页面点 "uploading an existing file"，
   把解压后的全部文件和文件夹整个拖进去（`.github`、`data`、`docs`、
   `scripts`、`tests` 文件夹都可以整拖），提交。注意别漏掉以点开头的
   `.github` 文件夹——它装着自动化；拖拽时确认它在上传列表里。
5. **手动跑一次确认**：进仓库 Actions 页，选
   "Update prices (daily gate)" → Run workflow。等它变绿后刷新仓库
   首页，确认价格表已生成、邀请链接已变成真实链接。

## 之后

- 什么都不用管。试运行 7 天每天自动更新；第 7 天仓库会自动开一个
  Issue 问你是否继续，你回复「继续」或「停止」两个字即可。
  7 天不回复会自动停用，仓库内容保留。
- 回复「继续」后改为每 7 天更新一次，每月看一眼即可，
  见 [maintenance.md](maintenance.md)。
- 推广文案在 [promotion.md](promotion.md)，发之前把 `[仓库地址]`
  换成你的仓库地址；先给价值、链接放最后，别刷屏。

## 不用 git 命令的路径说明

上面五步全部在网页完成，不需要安装 git、不需要命令行。
本地压缩包里的 git 提交记录只是成品存档，网页上传时不需要它；
上传的是文件本身。自动提交由 GitHub Actions 用仓库自带令牌完成，
你不用创建或保管任何 token。
