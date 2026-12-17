# tvbox-src

把上游 TVBox **JSON 配置**转换成可直接使用的 **JS 配置**，每天自动同步。

## 用起来

在 TVBox / 影视仓 / 类似客户端的「配置地址」里填：

```
https://raw.githubusercontent.com/1059742036/shouye/tvbox/tvbox/index.config.js
```

（如果访问 raw 慢，前面加代理前缀，比如 `https://gh-proxy.org/`）

## 内容

| 文件 | 说明 |
|---|---|
| `index.config.js` | 转换后的配置，`module.exports` 直接导出，含 `default` 兼容 ESM |
| `index.config.js.md5` | 内容校验值，客户端可用它判断是否更新 |
| `convert.py` | 转换器：拉上游 JSON → 生成 JS |
| `.github/workflows/sync.yml` | 每天 02:15 UTC 自动拉取、转换、提交 |

## 上游

```
https://raw.githubusercontent.com/wliqi495-create/jaychou123/refs/heads/main/yingshi/test1.json
```

改上游：编辑 `convert.py` 里的 `DEFAULT_URL`，或本地跑 `python3 convert.py --url <新地址>`。

## 本地手动跑

```bash
python3 convert.py                 # 拉上游并生成
python3 convert.py --src a.json    # 用本地文件
node -e "console.log(require('./index.config.js').sites.length)"   # 校验
```

## 注意

- 配置里的 `spider` 字段指向的 jar 由上游维护，本仓库不改写它。
- 站点的可用性取决于上游与各站自身，转换只做格式，不保证源可用。
- 若上游改了结构（不是 TVBox 标准字段），`convert.py` 会把未知字段原样保留，不会丢功能。
