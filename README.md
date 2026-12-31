# Biyani Scroll Story — 3D

True 3D scroll story (Three.js, self-hosted in `vendor/`): shop shutter rises -> first WhatsApp sale bubble -> invoice -> part-payment coins -> stock box + low-stock alert -> delivery scooter expenses -> profit bars + books-balanced stamp. Sticky stage, scroll-driven camera, sideways chapter cards (compact bottom sheet with Hide/Show cards toggle so the 3D stays visible), live phone screen per chapter, counter with sample figures.

Sample shop story — figures illustrative, not a real business. CTA: https://biyani.com.ng (Biyani by NaajihBiz). Free until Feb 2027, then Pro ₦5,000/month, no card to start.
Deploy: static folder on Vercel (project `biyani-scroll-story`, connected to this repo; push to `main` deploys). Live: https://biyani-scroll-story.vercel.app
Reduced-motion + no-WebGL fallback included. Verified at 390px with headless Chromium screenshots across all 7 chapters.
