document.addEventListener("DOMContentLoaded", async () => {
  const body = document.getElementById("body-image-wallpaper");
  if (!body) return;

  try {
    const response = await fetch("/api/wallpaper", { cache: "no-store" });
    if (!response.ok) {
      throw new Error(`Wallpaper request failed: ${response.status}`);
    }

    const { wallpaper_url: wallpaperUrl } = await response.json();
    if (!wallpaperUrl) return;

    const image = new Image();
    image.onload = () => {
      body.style.backgroundImage = `url("${wallpaperUrl}")`;
    };
    image.onerror = () => {
      console.error("Could not load wallpaper image:", wallpaperUrl);
    };
    image.src = wallpaperUrl;
  } catch (error) {
    console.error("Could not load wallpaper:", error);
  }
});