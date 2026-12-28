# Google Play and App Store

Checked 28 Dec 2026. Store rules change often: open the linked page before giving a date.

| Rule | Effect on the plan |
|---|---|
| Google Play **personal** accounts created after 13 Nov 2023 need a closed test with at least 12 testers opted in for the last 14 days without a break, then apply for production ([Google](https://support.google.com/googleplay/android-developer/answer/14151465?hl=en)) | Recruit testers in stage 3, 15 or more in case some leave. Allow three to four weeks from first closed build to launch (estimate) |
| Google review can take up to 7 days or longer for some accounts ([Google](https://support.google.com/googleplay/android-developer/answer/9859751?hl=en)) | No launch date the day after submitting |
| Google Play raises the required target API level regularly ([Google](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en)) | Yearly upgrade in stage 11 |
| Apple: privacy policy, account deletion inside the app if it has accounts, more than a repackaged website ([Apple](https://developer.apple.com/app-store/review/guidelines/)) | Requirements in stage 2 |
| Apple reviews 90% of submissions within 48 hours ([Apple](https://developer.apple.com/distribute/app-review/)) | Plan for a rejection and a second round |

**No real rollback.** People who installed a version keep it. From the first version include server-side feature flags, an API that still serves older apps, and an "update required" screen. Release by percentage and be ready to halt.

Targets: iOS 44 by 44 pt, Android 48 by 48 dp.

If the idea does not need deep device features, a responsive website avoids these rules while the idea is still being tested.
