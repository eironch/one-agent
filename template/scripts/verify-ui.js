const { chromium } = require("playwright");

async function verify() {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  
  try {
    console.log("Navigating to http://localhost:5173...");
    await page.goto("http://localhost:5173", { waitUntil: "networkidle", timeout: 15000 });
    
    // Check for common error indicators or missing content
    const content = await page.content();
    if (content.includes("Error") && content.includes("connection")) {
       throw new Error("Page seems to be an error page.");
    }

    console.log("Page loaded successfully.");
    const title = await page.title();
    console.log(`Page title: ${title}`);
    
    await browser.close();
    process.exit(0);
  } catch (err) {
    console.error(`Verification Failed: ${err.message}`);
    await browser.close();
    process.exit(1);
  }
}

verify();
