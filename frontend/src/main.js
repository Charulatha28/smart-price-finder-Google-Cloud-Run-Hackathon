import { createApp } from "vue";
import { createPinia } from "pinia";
import router from "./router";
import App from "./App.vue";
import "./assets/main.css";

import VueGoogleMaps from "@fawmi/vue-google-maps"; // ✅ Add this

const app = createApp(App);

app.use(createPinia());
app.use(router);

// ✅ Load Google Maps API key from .env
app.use(VueGoogleMaps, {
  load: {
    key: import.meta.env.VITE_GOOGLE_MAPS_API_KEY,
    libraries: "places",
  },
});

app.mount("#app");
