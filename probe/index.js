// 探针源：只验证 UZN 能不能下载/解析，不含任何真实站点
var spider = {
  init: function (ext) { return true; },
  home: function (filter) {
    return { class: [{ type_id: "probe", type_name: "探针频道" }] };
  },
  homeVod: function () {
    return { list: [{ vod_id: "1", vod_name: "如果看到这条，说明源能下载并解析", vod_pic: "", vod_remarks: "probe" }] };
  },
  category: function (tid, pg, filter, ext) {
    return { page: 1, pagecount: 1, limit: 20, total: 1, list: [] };
  },
  detail: function (id) { return { list: [] }; },
  search: function (wd, quick) { return { list: [] }; },
  play: function (flag, id) { return { parse: 0, url: "" }; }
};
module.exports = spider;
module.exports.default = spider;
