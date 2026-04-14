# Gitee Repo Setup

## 建议
如果现在没有稳定 VPN，就先不要卡 GitHub。
先走这条路线：

1. 先把项目发到 **Gitee**
2. 先用于作品集展示 / 备份 / 发给别人看
3. 以后网络稳定了，再镜像到 GitHub

## 建议仓库名
`film-llm-wiki`

## 建议描述
`A practical LLM Wiki demo with structured film entries, grounded Q&A, and incremental updates.`

## 推送命令
在 Gitee 新建一个空仓库后执行：

```bash
cd /home/xqli/.hermes/hermes-agent/film-llm-wiki
git commit -m "feat: add Film LLM Wiki portfolio demo"
git remote add origin <your-gitee-repo-url>
git push -u origin main
```

## 如果已经有 origin
如果提示 origin 已存在：

```bash
git remote remove origin
git remote add origin <your-gitee-repo-url>
git push -u origin main
```

## 后续
等网络条件好了，再补：
- GitHub 镜像
- README 截图
- 作品集主页
