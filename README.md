# AI杂货铺

[访问博客](https://itpromiseland.github.io/ai-zahuopu/) · [写文章](https://github.com/itpromiseland/ai-zahuopu/new/main/_posts) · [上传图片](https://github.com/itpromiseland/ai-zahuopu/upload/main/images)

文件名使用当天日期加英文短名，如 2026-12-20-first-note.md。每篇使用不同文件名。复制下方模板，修改后提交到 main。首页和栏目自动更新。可删除示例图片行。

```markdown
---
title: "我的第一篇笔记"
category: 工具
---

第一段自动作为摘要。

![图片说明]({{ site.baseurl }}/images/shop.svg)

## 使用心得

这里写正文。
```

图片先上传到 images，再将 shop.svg 换成实际文件名。公开仓库中的所有文件和历史提交均可被浏览，请勿上传密钥和私人资料。部署进度见 Actions。

## 发布时图片优化

照常上传 JPG、JPEG、PNG 到 images，Markdown 仍引用原文件名，例如 `![图片]({{ site.baseurl }}/images/test.jpg)`。每次发布时自动生成 WebP 并改写网页中对应的本地 src 和 href。宽度上限 1600px，目标 200 KB，复杂图片可能超出。跳过动画、SVG 及无需缩小且转码后更大的图片。源仓库保留原图，因此请勿上传隐私图片。请分享文章地址，原图直链可能随转换改变。
