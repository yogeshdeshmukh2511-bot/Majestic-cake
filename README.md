# Majestic Cakes - APK बनवण्याची पद्धत (फ्री, कॉम्प्युटरवर काहीही install न करता)

1. github.com वर फ्री खाते उघडा आणि नवीन repository बनवा (नाव: majestic-cakes).
2. ही ZIP unzip करा आणि आतल्या सगळ्या फाईल्स/फोल्डर्स repository मध्ये upload करा (Add file > Upload files).
   - .github फोल्डर upload होत नसेल तर: Add file > Create new file, नाव द्या  .github/workflows/build-apk.yml  आणि त्या फाईलमधला मजकूर paste करा.
3. वरती "Actions" टॅब > "Build APK" > "Run workflow" दाबा.
4. ५-८ मिनिटांनी काम पूर्ण झाल्यावर त्या run मध्ये खाली "majestic-cakes-apk" डाउनलोड करा. त्यातली app-debug.apk फोनमध्ये install करा.

टीप: हा debug APK आहे. Play Store वर टाकण्यासाठी signed release APK/AAB लागेल.

