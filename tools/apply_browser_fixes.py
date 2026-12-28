#!/usr/bin/env python3
"""Apply narrowly-scoped build fixes to the reconstructed AEGIS Android source."""
from pathlib import Path

repo_root = Path(__file__).resolve().parent.parent
source = repo_root / "AEGIS-Browser/app/src/main/java/org/aegis/browser/MainActivity.java"
if not source.is_file():
    raise SystemExit(f"Missing source file: {source}")

text = source.read_text(encoding="utf-8")
start_marker = "    private void startExtensionInstall("
end_marker = "    private boolean isAmoXpiUrl("
start = text.find(start_marker)
end = text.find(end_marker, start + len(start_marker))
if start < 0 or end < 0:
    raise SystemExit("Could not locate extension installation method; refusing to patch unknown source")

replacement = '''    private void startExtensionInstall(String location, String installationMethod, File cleanupFile) {
        if (runtime == null || isFinishing()) {
            if (cleanupFile != null) cleanupFile.delete();
            return;
        }
        Toast.makeText(this, "Проверка подписи и совместимости дополнения…", Toast.LENGTH_SHORT).show();
        try {
            runtime.getWebExtensionController().install(location, installationMethod)
                    .accept(extension -> {
                        // GeckoView WebExtensionController methods require the Android UI thread.
                        // GeckoResult listeners may run on a worker thread, so re-enter the UI thread
                        // before retrieving the controller and applying the private-browsing default.
                        runOnUiThread(() -> runtime.getWebExtensionController()
                                .setAllowedInPrivateBrowsing(extension, false)
                                .accept(updated -> runOnUiThread(() -> {
                                    if (cleanupFile != null) cleanupFile.delete();
                                    Toast.makeText(this, "Дополнение установлено: "
                                            + (extension.metaData.name == null ? extension.id : extension.metaData.name),
                                            Toast.LENGTH_LONG).show();
                                    showExtensionsManager();
                                }), error -> runOnUiThread(() -> {
                                    if (cleanupFile != null) cleanupFile.delete();
                                    Toast.makeText(this, "Установлено, но не удалось применить настройки приватности",
                                            Toast.LENGTH_LONG).show();
                                    showExtensionsManager();
                                })));
                    }, error -> runOnUiThread(() -> {
                        if (cleanupFile != null) cleanupFile.delete();
                        Toast.makeText(this, "Установка отклонена: подпись, формат или совместимость XPI не прошли проверку.",
                                Toast.LENGTH_LONG).show();
                    }));
        } catch (Throwable error) {
            if (cleanupFile != null) cleanupFile.delete();
            Toast.makeText(this, "Не удалось запустить установку дополнения", Toast.LENGTH_LONG).show();
        }
    }

'''

source.write_text(text[:start] + replacement + text[end:], encoding="utf-8")
print("Applied GeckoView UI-thread fix to WebExtensionController callbacks")
