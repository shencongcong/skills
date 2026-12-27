# 工作台接口与核验方法

此参考适用于本地「公众号内容运营」工作台。先用当前项目的 `server.js`、`lib/content.js` 和 `lib/wechat.js` 核对接口；其他工作台使用其已有的草稿入口。下面的路径相对于当前服务地址。

## 找到实际账号

1. 通过 `GET /api/content/state` 读取已配置的方向及账号。用 `GET /api/wechat/config?channel=<方向>` 复核 `appid`、`secretSet` 和 `mock`。`mock: true` 是演示环境；真实草稿需要正式绑定。
2. 当前项目的方向名和账号别名可能与微信公众号的真实名称不同。用目标账号的已授权凭据，向微信官方 `GET /cgi-bin/account/getaccountbasicinfo` 查询昵称，或从官方后台核对 AppID。通过可信服务端获取凭据，查询结果提取昵称即可。AppSecret、访问令牌和回传的无关账号信息留在受信任环境中。
3. 通过 `GET /api/wechat/capability?channel=<方向>` 判断当前账号的草稿权限。关注 `draft.ok`；草稿权限与发布权限分别判断。遇到 IP 白名单或账号权限错误，指出具体配置，继续保留文章和封面。

## 提交通用图文

### 在文章中心保存可编辑版本

向 `POST /api/content/article` 传入 `channel`、`title`、`author`、`digest`、`body`、`materialIds` 和 `editorData`。新文章省略 `id`，已有本地文章在同一方向下更新时带 `id`。Markdown 版使用 `editorData.mode = "md"`，把正文放在 `editorData.md`，封面放在 `editorData.cover`。保留返回的 `result.id`。

### 创建公众号草稿

向 `POST /api/wechat/articles` 传入以下字段。正文 HTML 保留原文章的段落、标题、列表及引用；用内联样式做必要排版。标题与摘要有独立字段。

```json
{
  "mode": "draft",
  "channel": "<已核对的方向>",
  "expectedAppid": "<微信核对过的 AppID>",
  "articleId": "<文章中心 ID>",
  "editorSubmission": true,
  "article": {
    "title": "<原文章标题>",
    "author": "",
    "digest": "<摘要>",
    "content": "<p>已排版的正文</p>",
    "cover": "data:image/jpeg;base64,<封面数据>"
  }
}
```

- 当前工作台限制标题不超过 64 个字、作者不超过 16 个字、摘要不超过 120 个字。正文 HTML 小于 1 MB。封面优先用约 2.35:1 的横图，输出 JPG 或 PNG，控制在工作台编辑器的 2 MB 范围内。
- 已有关联素材的文章保留 `materialIds`。日报等专用编辑器使用该方向现有的渲染和存草稿流程，由它处理对应的素材校验。通用图文使用自己的文章渠道和内容。
- HTTP 成功后检查 `ok`、`record.status`、`record.appid` 和 `record.draftMediaId`。核对该记录对应本次 `articleId`，并检查可能存在的正文图片上传警告。

## 复核和处理重复提交

- 用 `GET /api/wechat/history?channel=<方向>` 查工作台记录，并按 `articleId` 和目标 AppID 匹配。工作台会按已登记的 `articleId` 返回原有提交结果；保留这个 ID 可避免为同一篇反复创建草稿。
- 用同一账号的授权调用微信官方 `POST /cgi-bin/draft/get`，请求体为 `{"media_id":"<草稿素材 ID>"}`。检查返回图文的标题、正文关键内容和 `thumb_media_id`。有多篇同名草稿时优先按素材 ID 查找。账号没有读回权限时，可在授权登录的公众号后台核对。
- 提交超时或本地记录缺失时，先核对工作台历史和远端草稿列表。若远端有对应草稿，使用原记录；仅在确认没有同一草稿后，使用原 `articleId` 继续提交。仍无法判断时，保留本地版本并报告结果不明。
