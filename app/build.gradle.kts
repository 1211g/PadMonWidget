plugins {
    id("com.android.application")
}

android {
    namespace = "com.example.padmonwidget"
    compileSdk = 34

    defaultConfig {
        applicationId = "com.example.padmonwidget"
        minSdk = 26
        targetSdk = 34
        versionCode = 9
        versionName = "6.0"
    }

    signingConfigs {
        create("release") {
            storeFile = rootProject.file("padmon-release.jks")
            storePassword = "padmon2026"
            keyAlias = "padmon"
            keyPassword = "padmon2026"
        }
    }

    buildTypes {
        release {
            isMinifyEnabled = false
            signingConfig = signingConfigs.getByName("release")
        }
    }

    // Lint's dependency jars are not in the offline cache; skip lint for release builds.
    lint {
        checkReleaseBuilds = false
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
}
