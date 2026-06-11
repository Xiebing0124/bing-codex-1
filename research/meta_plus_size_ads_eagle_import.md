# Meta Plus-Size Womenswear UGC Try-On Ad Leads for Eagle

Date prepared: 2026-06-11

## Important limitations

- Meta Ad Library reliably exposes **active** non-political ads. Inactive historical non-political ads from 2025 may not be available unless they are still active or visible through another ad-intelligence tool.
- This environment cannot reach Facebook/Meta directly and Eagle's local API is not running, so the actual MP4 files were not downloaded into Eagle here.
- Use the links below in a browser with Meta access. For each result set, open candidate video ads and save the video/page into Eagle with the listed tags. Confirm the ad card shows 5+ duplicated/variant copies before final selection.

## Five candidate video-search links

| # | Brand | Meta Ad Library video link | What to verify |
|---|---|---|---|
| 1 | Halara | https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&media_type=video&q=halara%20plus%20size%20try%20on&search_type=keyword_unordered | UGC on-body plus-size/curvy try-on; 5+ active copies/variants; started 2025–2026. |
| 2 | SHEIN Curve | https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&media_type=video&q=SHEIN%20Curve%20plus%20size%20try%20on&search_type=keyword_unordered | Creator haul/try-on style; plus-size woman; 5+ repeated copies/variants; started 2025–2026. |
| 3 | Torrid | https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&media_type=video&q=Torrid%20plus%20size%20try%20on&search_type=keyword_unordered | Plus-size-native try-on/styling video; 5+ duplicated active ads; started 2025–2026. |
| 4 | Cider Curve | https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&media_type=video&q=Cider%20Curve%20plus%20size%20try%20on&search_type=keyword_unordered | CIDER Curve UGC try-on; Western/European/American female model; 5+ copies/variants; started 2025–2026. |
| 5 | BloomChic | https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&media_type=video&q=BloomChic%20plus%20size%20try%20on&search_type=keyword_unordered | Plus-size womenswear benchmark; UGC try-on; 5+ copied variants; started 2025–2026. |

## Eagle API import

I added and ran `scripts/import_meta_ads_to_eagle.py`, which posts each row in `research/meta_plus_size_ads_eagle_import.csv` to Eagle's local bookmark endpoint:

```bash
python3 scripts/import_meta_ads_to_eagle.py --output research/eagle_api_import_result.json
```

Run result in this environment: Eagle is not listening on `http://localhost:41595`, so all five API calls returned `Connection refused`. The full payload/error log is saved in `research/eagle_api_import_result.json`.

To complete the import on your machine, open Eagle first, then rerun the command above from the repo root. The script imports these Meta Ad Library leads as Eagle bookmarks with brand/query/verification annotations and tags.

## Eagle tagging suggestion

Use tags:

`meta`, `plus-size`, `womenswear`, `ugc`, `try-on`, `on-body`, `欧美女性`, `2025-2026`, plus the brand tag.
