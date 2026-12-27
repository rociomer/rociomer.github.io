---
layout: single
permalink: /vegan/
title: "Vegan"
excerpt: "What a few years of eating plants adds up to, with the numbers and their caveats."
author_profile: true
---

<link rel="stylesheet" href="/assets/css/vegan.css">

I was vegetarian from September 2018 to December 2020, and I have been vegan since January 2021. I've been motivated by both ethical and environmental reasons. Though socially it is really challenging and I've certainly had moments of weakness, I do not think I will ever go back unless something majorly changes about the way meat and dairy are produced.

## What does it mean, practically-speaking, for me?

Per year, compared with an average UK meat-eater,<sup><a href="#ref-1">[1]</a>,<a href="#ref-2">[2]</a></sup> with the emissions scaled to my roughly 1,800 kcal a day:

<div class="vegan-table-wrap" role="region" aria-label="Effect per year of a vegetarian and a vegan diet" tabindex="0">
<table class="vegan-table">
  <thead>
    <tr>
      <th scope="col">Per year</th>
      <th scope="col">Vegetarian</th>
      <th scope="col">Vegan</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">Animals not bred or caught <sup><a href="#ref-2">[2]</a></sup></th>
      <td>~175</td>
      <td>~175</td>
    </tr>
    <tr>
      <th scope="row" class="vegan-indent">of which land animals (mostly chickens) <sup><a href="#ref-2">[2]</a></sup></th>
      <td>~20</td>
      <td>~20</td>
    </tr>
    <tr>
      <th scope="row">Greenhouse gases avoided (CO<sub>2</sub>e) <sup><a href="#ref-1">[1]</a></sup></th>
      <td>~0.95 t</td>
      <td>~1.5 t</td>
    </tr>
  </tbody>
</table>
</div>

Since September 2018, that adds up to roughly 1,460 animals not bred or caught, about 165 of them land animals, and about 11 t CO<sub>2</sub>e avoided (as of December 2026).<sup><a href="#ref-1">[1]</a>,<a href="#ref-2">[2]</a></sup> The animal estimate counts meat and fish only, so it is the same for both diets; it is a per-person average and is not scaled to my size.<sup><a href="#ref-2">[2]</a></sup> To me this is really significant. 

For perspective, ~11 t CO<sub>2</sub>e is roughly 3.6 economy round trips Copenhagen – Los Angeles (~3.1 t each) or ~37 round trips Gothenburg – Frankfurt (~0.30 t each), counting the flights' non-CO<sub>2</sub> warming effects.<sup><a href="#ref-6">[6]</a></sup>

## What would a few vegan days a week do?

It does not have to be all or nothing. Move the slider to see what a given number of vegan days a week would add up to over a year.

<div class="vegan-calc" id="vegan-calc">
  <div class="vegan-calc__inputs">
    <div class="vegan-calc__field">
      <label for="vegan-days">Vegan days per week: <output id="vegan-days-out" for="vegan-days">3</output></label>
      <input type="range" id="vegan-days" min="0" max="7" step="1" value="3" list="vegan-days-ticks">
      <datalist id="vegan-days-ticks">
        <option value="0"></option><option value="1"></option><option value="2"></option><option value="3"></option><option value="4"></option><option value="5"></option><option value="6"></option><option value="7"></option>
      </datalist>
      <div class="vegan-calc__scale" aria-hidden="true"><span>0</span><span>1</span><span>2</span><span>3</span><span>4</span><span>5</span><span>6</span><span>7</span></div>
    </div>
    <div class="vegan-calc__field">
      <label for="vegan-baseline">Current diet (optional)</label>
      <select id="vegan-baseline">
        <option value="low">Low meat-eater (under 50 g of meat a day)</option>
        <option value="medium" selected>Medium meat-eater (average UK meat-eater, 50–99 g a day)</option>
        <option value="high">High meat-eater (100 g or more a day)</option>
      </select>
    </div>
  </div>

  <div class="vegan-calc__outputs" id="vegan-results" role="group" aria-live="polite" aria-atomic="true" aria-label="Estimated effect per year">
    <div class="vegan-calc__card">
      <div class="vegan-calc__label">CO<sub>2</sub>e avoided per year <sup><a href="#ref-1">[1]</a></sup></div>
      <div class="vegan-calc__value" id="vegan-co2">about 710 kg</div>
    </div>
    <div class="vegan-calc__card">
      <div class="vegan-calc__label">Animals spared per year <sup><a href="#ref-2">[2]</a></sup><a href="#vegan-note-animals" class="vegan-fn" aria-label="Footnote on the animal figure">*</a></div>
      <div class="vegan-calc__value" id="vegan-animals">about 75</div>
      <div class="vegan-calc__detail" id="vegan-land">of which about 9 land animals</div>
    </div>
    <div class="vegan-calc__card">
      <div class="vegan-calc__label">Same emissions as <sup><a href="#ref-6">[6]</a></sup></div>
      <div class="vegan-calc__value" id="vegan-flights">about 2.4</div>
      <div class="vegan-calc__detail">Gothenburg – Frankfurt economy round trips</div>
    </div>
  </div>

  <noscript><p class="vegan-calc__note">The calculator needs JavaScript. Without it, the default shown is 3 vegan days a week for a medium meat-eater; the formulas are below.</p></noscript>

  <p class="vegan-calc__note" id="vegan-note-animals">* The animal figure is a UK average for someone who stops eating meat and fish,<sup><a href="#ref-2">[2]</a></sup> and I keep it the same for all three diets: I have no sourced breakdown by how much meat someone eats, so it is probably too high for low meat-eaters and too low for high meat-eaters.</p>

  <details class="vegan-details">
    <summary>How this is calculated</summary>
    <div class="vegan-details__body">
      <p><strong>Diet emissions.</strong> Median daily greenhouse gas emissions by diet group, in kg CO<sub>2</sub>e standardised to 2,000 kcal a day, from a study of 55,504 people in the UK:<sup><a href="#ref-1">[1]</a></sup></p>
      <ul>
        <li>Vegan: 2.47</li>
        <li>Vegetarian: 4.16</li>
        <li>Low meat-eater (under 50 g of meat a day): 5.37</li>
        <li>Medium meat-eater (50–99 g a day): 7.04</li>
        <li>High meat-eater (100 g or more a day): 10.24</li>
      </ul>
      <p>The food-level footprints behind those figures come from a review of 570 life-cycle assessments covering more than 38,000 farms in 119 countries.<sup><a href="#ref-1">[1]</a>,<a href="#ref-7">[7]</a></sup></p>
      <p><strong>Calculator.</strong></p>
      <ul>
        <li>CO<sub>2</sub>e avoided per year = (current diet − 2.47) × 365 × (vegan days ÷ 7). For a medium meat-eater at 7 days: (7.04 − 2.47) × 365 ≈ 1,668 kg.</li>
        <li>Animals per year = 175 × (vegan days ÷ 7); land animals = 20 × (vegan days ÷ 7).<sup><a href="#ref-2">[2]</a></sup></li>
        <li>Flight equivalent = CO<sub>2</sub>e avoided ÷ 300 kg per Gothenburg – Frankfurt round trip.</li>
        <li>The calculator uses 2,000 kcal a day. Results are rounded (to the nearest 10 kg, 0.1 t, 5 animals and 0.1 trips) because the inputs do not support more precision than that.</li>
      </ul>
      <p><strong>My own numbers.</strong> The same daily figures, multiplied by 0.9 for my roughly 1,800 kcal a day and by 365: (7.04 − 4.16) for a vegetarian year and (7.04 − 2.47) for a vegan year. The total covers 28 vegetarian months and 72 vegan months. Animals: 175 a year, about 20 of them land animals, over the same 100 months.<sup><a href="#ref-1">[1]</a>,<a href="#ref-2">[2]</a></sup></p>
      <p><strong>Flights.</strong> 170 g CO<sub>2</sub>e per passenger-km, the 2017 average for Swedish residents' international air travel: 90 g of CO<sub>2</sub> multiplied by 1.9 to include non-CO<sub>2</sub> effects such as contrails.<sup><a href="#ref-6">[6]</a></sup> The distances are my own great-circle estimates: about 9,000 km Copenhagen – Los Angeles and about 880 km Gothenburg – Frankfurt, each way. The report itself notes that the 1.9 factor is probably an overestimate for short trips,<sup><a href="#ref-6">[6]</a></sup> so the Frankfurt comparison is on the generous side for flying.</p>
    </div>
  </details>
</div>

## What these numbers do and don't mean

- **"Spared" means not bred or caught.** One person's demand does not reduce production one-for-one. Adjusted for market effects, the UK estimate is 24–110 animals a year rather than 175.<sup><a href="#ref-2">[2]</a></sup>
- **Most of the animal count is fish and shellfish**, which is the least certain part.<sup><a href="#ref-2">[2]</a></sup> A separate global estimate that counts only vertebrates arrives at about 105 a year for a fully plant-based diet, and its author calls it very rough.<sup><a href="#ref-4">[4]</a></sup>
- **The figures use an average UK meat-eater.** Other countries differ. The same kind of estimate for the US gives 371 to 582 animals a year, most of them shellfish, fish caught for feed and bycatch, and about 25 of them land animals.<sup><a href="#ref-3">[3]</a></sup>
- **The diet figures are CO<sub>2</sub>-equivalent**, so they include methane and nitrous oxide, and they are standardised to 2,000 kcal a day. They are medians with wide uncertainty intervals; for vegans the 95% interval is 2.09 to 3.36 kg a day.<sup><a href="#ref-1">[1]</a></sup>
- **Greenhouse gases are only one dimension.** Land use is another: one estimate is that if everyone shifted to a plant-based diet, global agricultural land use would shrink from 4.1 to 1 billion hectares.<sup><a href="#ref-8">[8]</a></sup>
- **Eggs.** It takes about 6.3 chickens to make 1,000 eggs once male chicks and hens that die before laying are included (US data).<sup><a href="#ref-5">[5]</a></sup>
- **My pets are separate.** I share my life with a small dog and a cat. Feeding them probably adds around 0.8 t CO<sub>2</sub>e a year, though estimates range from about 0.3 t to well over 1 t depending on how much wet food they eat and how by-products are counted.<sup><a href="#ref-10">[10]</a>,<a href="#ref-11">[11]</a>,<a href="#ref-12">[12]</a></sup> I would have them whether or not I ate meat, so they do not change the diet comparison above, but people often ask about them and whether they are also vegan (they are not; I do not feel myself competent enough in dog and cat nutrition to work out vegan diets for them).
- **Nutrition.** The Academy of Nutrition and Dietetics' position is that, in adults, appropriately planned vegetarian and vegan diets can be nutritionally adequate; the paper covers adults who are not pregnant or lactating.<sup><a href="#ref-9">[9]</a></sup> A reliable source of vitamin B12 is needed.<sup><a href="#ref-9">[9]</a></sup> I take a daily multivitamin for this that also covers iron.

## Eating vegan in Gothenburg

Though Gothenburg is a fish city, it is also very vegan-friendly and most places will have a vegan option. Some of my favorite restaurants and options:

- The vegan ramen at [Ramen-Ya](https://www.google.com/maps/search/?api=1&query=Ramen-Ya%20Linn%C3%A9platsen%20G%C3%B6teborg).
- [Silvis](https://www.google.com/maps/search/?api=1&query=Silvis%20Nordhemsgatan%2018%20G%C3%B6teborg), for Palestinian food.
- [SeaCup](https://www.google.com/maps/search/?api=1&query=SeaCup%20S%C3%B6rhallskajen%2016A%20G%C3%B6teborg) café, which usually has a vegan pasta and really lovely staff.
- [Julie's Café](https://www.google.com/maps/search/?api=1&query=Julie%27s%20Caf%C3%A9%20Karl%20Johansgatan%20122%20G%C3%B6teborg), especially for the amazing vegan cheeses.
- The three-course vegan option at [Sjöbaren Haga](https://www.google.com/maps/search/?api=1&query=Sj%C3%B6baren%20Haga%20Nygata%2025%20G%C3%B6teborg), for when you go with people who must eat fish.
- [Bar Bez Mleczny](https://www.google.com/maps/search/?api=1&query=Bar%20Bez%20Mleczny%20Kungsgatan%2010B%20G%C3%B6teborg), everything is vegan.
- The champagne at [Skanshof](https://www.google.com/maps/search/?api=1&query=Skanshof%20Haga%20Kyrkogata%2014%20G%C3%B6teborg), good vibes though the place as a whole is not too vegan-friendly.

There are more restaurants I like, these are just my favorites.

## References

<ol class="vegan-refs">
  <li id="ref-1">Scarborough P., Clark M., Cobiac L., Papier K., Knuppel A., Lynch J., Harrington R., Key T., Springmann M. (2023). Vegans, vegetarians, fish-eaters and meat-eaters in the UK show discrepant environmental impacts. <em>Nature Food</em> 4, 565–574. <a href="https://doi.org/10.1038/s43016-023-00795-w">https://doi.org/10.1038/s43016-023-00795-w</a></li>
  <li id="ref-2">Animal Charity Evaluators. UK vegetarian estimate (175 animals a year, about 20 of them land animals; 24–110 with elasticity). <a href="https://animalcharityevaluators.org/?p=6672">https://animalcharityevaluators.org/?p=6672</a></li>
  <li id="ref-3">Sethu H. (2012, updated 2015). How many animals does a vegetarian save? <em>Counting Animals</em>. <a href="https://countinganimals.com/how-many-animals-does-a-vegetarian-save/">https://countinganimals.com/how-many-animals-does-a-vegetarian-save/</a></li>
  <li id="ref-4">Salazar M. (2021). Effects of Diet Choices. Animal Charity Evaluators. <a href="https://animalcharityevaluators.org/wp-content/uploads/2024/09/Effects-of-Diet-Choices.pdf">https://animalcharityevaluators.org/wp-content/uploads/2024/09/Effects-of-Diet-Choices.pdf</a></li>
  <li id="ref-5">Cleveland D. A., Gee Q., Horn A., Weichert L., Blancho M. (2021). How many chickens does it take to make an egg? Animal welfare and environmental benefits of replacing eggs with plant foods at the University of California, and beyond. <em>Agriculture and Human Values</em> 38, 157–174. <a href="https://doi.org/10.1007/s10460-020-10148-z">https://doi.org/10.1007/s10460-020-10148-z</a> (<a href="https://cleveland.faculty.es.ucsb.edu/CV/2021_cleveland_et_al_how_many_chickens.pdf">PDF</a>)</li>
  <li id="ref-6">Kamb A., Larsson J. (2019). Climate footprint from Swedish residents' air travel. Chalmers University of Technology. <a href="https://research.chalmers.se/publication/508693/file/508693_Fulltext.pdf">https://research.chalmers.se/publication/508693/file/508693_Fulltext.pdf</a></li>
  <li id="ref-7">Poore J., Nemecek T. (2018). Reducing food's environmental impacts through producers and consumers. <em>Science</em> 360, 987–992. <a href="https://doi.org/10.1126/science.aaq0216">https://doi.org/10.1126/science.aaq0216</a></li>
  <li id="ref-8">Ritchie H. (2021). If the world adopted a plant-based diet, we would reduce global agricultural land use from 4 to 1 billion hectares. <em>Our World in Data</em>. <a href="https://ourworldindata.org/land-use-diets">https://ourworldindata.org/land-use-diets</a></li>
  <li id="ref-9">Raj S., Guest N. S., Landry M. J., Mangels A. R., Pawlak R., Rozga M. (2025). Vegetarian Dietary Patterns for Adults: A Position Paper of the Academy of Nutrition and Dietetics. <em>Journal of the Academy of Nutrition and Dietetics</em> 125(6), 831–846. <a href="https://doi.org/10.1016/j.jand.2025.02.002">https://doi.org/10.1016/j.jand.2025.02.002</a></li>
  <li id="ref-10">Leenstra F., Vellinga T., Bessei W. (2018). Environmental footprint of meat consumption of cats and dogs. <em>Lohmann Information</em> 52(1), 32–39. <a href="https://research.wur.nl/en/publications/environmental-footprint-of-meat-consumption-of-cats-and-dogs/">https://research.wur.nl/en/publications/environmental-footprint-of-meat-consumption-of-cats-and-dogs/</a></li>
  <li id="ref-11">Pedrinelli V., Teixeira F. A., Queiroz M. R., Brunetto M. A. (2022). Environmental impact of diets for dogs and cats. <em>Scientific Reports</em> 12, 18510. <a href="https://doi.org/10.1038/s41598-022-22631-0">https://doi.org/10.1038/s41598-022-22631-0</a></li>
  <li id="ref-12">Alexander P. (2023). How cats and dogs affect the climate – and what you can do about it. <em>The Conversation</em>. <a href="https://theconversation.com/how-cats-and-dogs-affect-the-climate-and-what-you-can-do-about-it-206812">https://theconversation.com/how-cats-and-dogs-affect-the-climate-and-what-you-can-do-about-it-206812</a></li>
</ol>

<script src="/assets/js/vegan-calculator.js" defer></script>
