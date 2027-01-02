# 散場隊友 STEP 03
2027-01-02 驗收版。解壓後開啟 index.html。六類沿用原站插畫，活動資訊連到外部公告或售票頁。僅示範同行，人數、路線與實際邀請不串接。舊版 btDemo 保留但不讀取，避免舊索引錯配。

## 資料更新
台灣時間當日到第 89 天，包含進行中活動及最後一天。開啟或重整時計算。日期為活動期間，不代表每天開放。只列有場次的縣市，不保證全面收錄。
在此目錄使用 Python 3.11+ 執行 python refresh.py，需連網及時區資料（Windows 可安裝 tzdata）。以文化部展覽、流行音樂公開資料和 manual.tsv 重建 events.js。來源異常時保留前次檔案。人工資料優先。人工補充每行以 Tab 分隔，依序填固定唯一 ID、六類之一、活動名、縣市（臺）、場地、開始日、結束日、HTTPS 公告。日期 YYYY-MM-DD，改期保留 ID。人工場次需自行追蹤異動。更新後請核對場次、重複資料及連結。
資料來源 https://data.gov.tw/dataset/6012 、https://cloud.culture.tw/frontsite/trans/SearchShowAction.do?category=17&method=doFindTypeJ 及各卡片所附連結。資料經篩選、欄位整理及分類。政府資料開放授權條款 https://data.gov.tw/license 。

## 預備排程
.github/workflows/events.yml 尚未部署。上線到 main 後預定台灣時間每日 05:23 檢查，異動時開資料 PR，需 Actions 有寫入及建立 PR 權限。審核合併後刪除 bot/events-refresh 分支，避免重複開單。有待審分支時會停止，若推送成功但開單失敗，可由該分支手動建 PR。排程未在 GitHub 實跑。
