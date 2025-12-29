<template>
  <div class="app-container text-gray-200">
    <section class="hero relative flex flex-col justify-center items-center text-center">
      <img src="@/assets/.jpg" class="hero-bg" />
      <div class="hero-overlay"></div>

      <div class="z-10">
        <h1 class="title">DealBasket</h1>
        <p class="subtitle">
          No more hopping between stores or apps. DealBasket guides your grocery decisions with clarity and confidence.
        </p>

        <button @click="scrollToSearch" class="start-btn">Start Comparing</button>
        <div class="scroll-indicator" @click="scrollToSearch">⌄</div>
      </div>
    </section>
    <section ref="searchSection" class="search-section py-20 bg-dark">
      <div class="search-card max-w-3xl mx-auto p-10 rounded-3xl space-y-6">
        <h2 class="search-title">Find The Best Deals</h2>

        <!-- INPUTS -->
        <div>
          <label class="label">What item?</label>
          <input v-model="item" class="input-box" placeholder="e.g., 1 LB Onion Bag" />
        </div>

        <div>
          <label class="label">Your Location (ZIP or Auto)</label>
          <div class="flex gap-2">
            <input v-model="location" class="input-box flex-1" placeholder="e.g., 47408" />
            <button @click="autoLocate" class="auto-btn">Auto</button>
          </div>
        </div>

        <div>
          <label class="label">What matters most to you?</label>
          <select v-model="preference" class="input-box select-box">
            <option value="cheap">Lowest Price</option>
            <option value="fast">Shortest Travel Time</option>
            <option value="quality">Higher Quality Produce</option>
            <option value="balanced">Best Overall Balance</option>
          </select>
        </div>

        <!-- FIND BUTTON -->
        <button @click="fetchPrice" :disabled="loading" class="search-btn">
          <span v-if="loading">⏳ Searching...</span>
          <span v-else>Find Best Price</span>
        </button>
      </div>

      <div v-if="result" class="action-grid max-w-6xl mx-auto mt-16 animate-pop">
        <div class="action-card" @click="scrollTo('priceSection')">
          <img src="@/assets/compare.jpg" class="action-img" />
          <h3>Compare Prices</h3>
          <p>Check store prices near you</p>
        </div>
        <div class="action-card" @click="scrollTo('mapSection')">
          <img src="@/assets/location.jpg" class="action-img" />
          <h3>View Store Locations</h3>
          <p>Distance, travel time, directions</p>
        </div>
        <div class="action-card" @click="scrollTo('suggestSection')">
          <img src="@/assets/ai.jpg" class="action-img" />
          <h3>AI Insights</h3>
          <p>Smart alternatives & recommendations</p>
        </div>
      </div>
    </section>

    <section v-if="result" ref="priceSection" class="results-section py-20 bg-dark">
      <h2 class="section-title">Price Comparison</h2>

      <div class="price-card max-w-6xl mx-auto p-6 rounded-3xl">
        <div v-for="(store, i) in result.estimates" :key="store.store"
             class="store-row"
             :class="{ 'best-store': store.store === result.best }">

          <div>
            <span class="store-name">{{ i + 1 }}. {{ store.store }}</span>
            <span v-if="store.store === result.best" class="best-tag">⭐ Best Value</span>
            <p class="meta">{{ store.distance }} • {{ store.duration }}</p>
            <p class="pack">{{ store.pack_note }}</p>
          </div>

          <div class="price-go">
            <span class="price">${{ (store.price_est ?? 0).toFixed(2) }}</span>
            <a :href="makeNavLink(store.latlng)" target="_blank" class="go-btn">🧭 Go</a>
          </div>
        </div>
      </div>
    </section>

    <section v-if="result" ref="mapSection" class="results-section py-20 bg-dark">
      <h2 class="section-title">Store Locations</h2>
      <div class="map-wrap max-w-5xl mx-auto rounded-3xl overflow-hidden">
        <GMapMap v-if="mapCenter" :center="mapCenter" :zoom="13" class="map">
          <GMapMarker v-for="store in result.estimates" :key="store.store" :position="store.latlng" />
        </GMapMap>
      </div>
    </section>

    <section v-if="result" ref="suggestSection" class="results-section py-20 bg-dark">
      <h2 class="section-title">AI Shopping Insights</h2>

      <div class="ai-card max-w-5xl mx-auto p-6 rounded-3xl">
        <p class="ai-text">You prioritized: <strong>{{ preferenceLabel }}</strong></p>
        <p class="ai-summary mt-4">{{ result.ai_summary }}</p>

        <div v-if="result.substitutes?.length" class="alt-box mt-6">
          <h3 class="alt-title">Smart Alternatives 🧠</h3>
          <div class="alt-flex">
            <span v-for="s in result.substitutes" :key="s" class="alt-chip">{{ s }}</span>
          </div>
        </div>
      </div>
    </section>

  </div>
</template>

<script>
export default {
  data() {
    return {
      item: "",
      location: "",
      preference: "balanced",
      result: null,
      loading: false,
      mapCenter: null,
    };
  },

  computed: {
    preferenceLabel() {
      return {
        cheap: "Lowest Price",
        fast: "Shortest Travel Time",
        quality: "Higher Quality Produce",
        balanced: "Best Balanced Choice"
      }[this.preference];
    }
  },

  methods: {
    scrollToSearch() {
      this.$refs.searchSection.scrollIntoView({ behavior: "smooth" });
    },
    scrollTo(ref) {
      this.$refs[ref].scrollIntoView({ behavior: "smooth" });
    },
    async fetchPrice() {
      try {
        this.loading = true;
        const res = await fetch(
          `http://127.0.0.1:8000/recommend?item_query=${this.item}&user_location=${this.location}&preference=${this.preference}`,
          { method: "POST" }
        );
        const data = await res.json();
        const merged = data.estimates.map(e => ({
          ...e,
          ...data.stores.find(s => s.store === e.store)
        }));
        this.result = { ...data, estimates: merged };
        this.mapCenter = merged[0]?.latlng || null;
      } finally {
        this.loading = false;
      }
    },
    autoLocate() {
      navigator.geolocation.getCurrentPosition(pos => {
        this.location = `${pos.coords.latitude},${pos.coords.longitude}`;
      });
    },
    makeNavLink(latlng) {
      return `https://www.google.com/maps/dir/?api=1&destination=${latlng.lat},${latlng.lng}`;
    }
  }
};
</script>

<style>
/*  Global Dark */
.bg-dark { background: #0f0f0f; }

/*  HERO */
.hero { height:100vh; position:relative; overflow:hidden; }
.hero-bg { position:absolute; width:100%; height:100%; object-fit:cover; filter:blur(3px) brightness(0.35); }
.hero-overlay { position:absolute; inset:0; background:rgba(0,0,0,0.45); }

.title { font-size:4.5rem; font-weight:800; margin-bottom:1rem; }
.subtitle { font-size:1.25rem; max-width:32rem; margin:auto; color:#d6d6d6; }

.start-btn {
  background:linear-gradient(90deg,#ffa3e3,#9cd6ff);
  padding:.9rem 2.6rem; border-radius:2rem; color:black; font-weight:600; margin-top:2rem;
}
.scroll-indicator { font-size:2rem; margin-top:2rem; cursor:pointer; animation:bounce 1.4s infinite; }
@keyframes bounce { 0%,100%{transform:translateY(0);} 50%{transform:translateY(6px);} }

/*  Search */
.search-card { background:#ffffff08; border:1px solid #ffffff22; backdrop-filter:blur(8px); }
.search-title { font-size:2rem; text-align:center; font-weight:700; }

.input-box { background:#ffffff0a; border:1px solid #ffffff33; padding:.8rem; border-radius:.7rem; color:white; width:100%; }
.auto-btn { background:#ffffff18; padding:.8rem 1.2rem; border-radius:.7rem; }
.search-btn { background:linear-gradient(90deg,#ffa3e3,#9cd6ff); padding:.9rem; border-radius:.7rem; color:black; font-weight:600; }

/*  Action Tiles */
.action-grid { display:flex; justify-content:center; gap:2rem; }
.action-card {
  background:#161616; border:1px solid #ffffff22; width:270px; text-align:center;
  padding:2rem 1rem; border-radius:1.5rem; cursor:pointer; transition:.25s;
}
.action-card:hover { transform:translateY(-8px); border-color:#ffa3e3; box-shadow:0 0 20px #ffb0ec44; }
.action-img { width:70px; height:70px; margin:auto 0 1rem; border-radius:10px; }

/*  Animation */
.animate-pop { animation:pop .6s ease-out; }
@keyframes pop { 0%{transform:scale(.8); opacity:0;} 100%{transform:scale(1); opacity:1;} }

/*  RESULTS */
.section-title { font-size:2rem; text-align:center; margin-bottom:2rem; font-weight:700; }
.price-card { background:#121212; border:1px solid #ffffff22; }
.store-row { background:#ffffff05; padding:1rem; border-radius:.7rem; margin-bottom:.6rem; display:flex; justify-content:space-between; }
.best-store { border:2px solid #ffd369; background:rgba(255,211,105,0.12); }
.best-tag { background:#ffd369; padding:2px 6px; border-radius:6px; font-weight:600; }

.price-go { display:flex; align-items:center; gap:1rem; }
.go-btn { background:#ffffff18; padding:.4rem .9rem; border-radius:.5rem; }
.map-wrap { border:1px solid #ffffff22; }
.map { width:100%; height:420px; }

/*  AI */
.ai-card { background:#161616; border:1px solid #ffffff22; }
.alt-flex { display:flex; flex-wrap:wrap; gap:.5rem; margin-top:.6rem; }
.alt-chip { padding:.45rem .9rem; background:#ffffff12; border:1px solid #ffffff33; border-radius:8px; }
</style>
