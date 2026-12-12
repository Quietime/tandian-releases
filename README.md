# 慢慢探 · Android 下载与地点目录

[下载正式版](https://github.com/Quietime/tandian-releases/releases/latest) · [正式版更新说明](version.json) · [目录清单](catalog-manifest.json)

慢慢探用于发现新加坡的餐饮和休闲去处。这个仓库分发安装包和可单独更新的公共地点目录。私人清单、账号信息和照片请保留在应用内。

| 文件 | 用途 |
| --- | --- |
| `version.json` | 正式版版本号、下载地址和变更说明 |
| `qa-version.json` | 测试通道，可能与正式版不同步 |
| `catalog-manifest.json` | 目录版本、最低兼容版本、条目数量和 SHA-256 |
| `food-catalog.json` | 餐饮条目，以 placeId 区分 |
| `activity-catalog.json` | 活动与路线，以 activityId 区分 |

发布前在根目录运行 `python3 tools/verify_catalog.py`。脚本离线检查版本兼容性、文件摘要、数量和重复编号。上传新安装包后还需验证下载链接。营业时间、价格和活动日期可能变化，出发前请查看场所的官方信息。
