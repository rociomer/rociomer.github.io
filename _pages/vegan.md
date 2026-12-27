---
layout: single
permalink: /vegan/
title: "Being vegan"
excerpt: "The effect of being vegan on the environment, with numbers."
author_profile: true
---

<link rel="stylesheet" href="/assets/css/vegan.css">

I was vegetarian from September 2018 to December 2020, and I have been vegan since January 2021. My reasons are ethical and environmental. For the record, I love the taste of meat (and most animal products), and I grew up with them; certain foods have so much significance for me, like birria de chivo and aguachiles. But the way these are produced right now means either (a) emissions and land use are low because the animals had to 'live' under atrocious conditions, or (b) the animals had what might be considered a good life but in turn their impact on the environment is significant and detrimental. Similar things can be said about fish. It is not always easy socially and culturally, and I have not been perfect at it, but I do not expect to go back unless the way meat, dairy, and fish are produced changes in a major way. I wanted to share some of my thoughts around this here.

## What would a few vegan days a week do?

Eating meat does not have to be all or nothing. Move the slider to see what a given number of vegan days a week would add up to over a year.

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
      <div class="vegan-calc__value" id="vegan-animals">about 10 to 47</div>
      <div class="vegan-calc__detail" id="vegan-land">up to about 75 counted one-for-one, about 9 of them land animals</div>
    </div>
    <div class="vegan-calc__card">
      <div class="vegan-calc__label">Same emissions as <sup><a href="#ref-6">[6]</a></sup></div>
      <div class="vegan-calc__value" id="vegan-flights">about 2.4</div>
      <div class="vegan-calc__detail">Gothenburg–Frankfurt economy round trips</div>
    </div>
  </div>

  <noscript><p class="vegan-calc__note">The calculator needs JavaScript. Without it, the default shown is 3 vegan days a week for a medium meat-eater; the formulas are below.</p></noscript>

  <p class="vegan-calc__note" id="vegan-note-animals">* The animal figures are UK averages for someone who stops eating meat and fish.<sup><a href="#ref-2">[2]</a></sup> The range allows for market effects, since one person eating less does not reduce production one-for-one; the upper figure assumes it does. I keep them the same for all three diets: I have no sourced breakdown by how much meat someone eats, so they are probably too high for low meat-eaters and too low for high meat-eaters.</p>

  <details class="vegan-details">
    <summary>How this is calculated</summary>
    <div class="vegan-details__body">
      <p><strong>Diet emissions.</strong> Median daily greenhouse gas emissions by diet group, in kg CO<sub>2</sub>e standardized to 2,000 kcal a day, from a study of 55,504 people in the UK:<sup><a href="#ref-1">[1]</a></sup></p>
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
        <li>Animals per year = 24 to 110 × (vegan days ÷ 7), adjusted for market effects. The upper figure is 175 × (vegan days ÷ 7), and land animals are 20 × (vegan days ÷ 7).<sup><a href="#ref-2">[2]</a></sup></li>
        <li>Flight equivalent = CO<sub>2</sub>e avoided ÷ 300 kg per Gothenburg–Frankfurt round trip.</li>
        <li>The calculator uses 2,000 kcal a day. Results are rounded (to the nearest 10 kg, 0.1 t, whole animal for the range, 5 animals for the upper figure, and 0.1 trips) because the inputs do not support more precision than that.</li>
      </ul>
      <p><strong>My own numbers.</strong> The same daily figures, multiplied by 0.9 for my roughly 1,800 kcal a day and by 365: (7.04 − 4.16) for a vegetarian year and (7.04 − 2.47) for a vegan year. The total covers 28 vegetarian months and 72 vegan months. Animals: 24 to 110 a year adjusted for market effects, or 175 a year one-for-one with about 20 of them land animals, over the same 100 months.<sup><a href="#ref-1">[1]</a>,<a href="#ref-2">[2]</a></sup></p>
      <p><strong>Flights.</strong> 170 g CO<sub>2</sub>e per passenger-km, the 2017 average for Swedish residents' international air travel: 90 g of CO<sub>2</sub> multiplied by 1.9 to include non-CO<sub>2</sub> effects such as contrails.<sup><a href="#ref-6">[6]</a></sup> The distances are my own great-circle estimates: about 9,000 km Copenhagen–Los Angeles and about 880 km Gothenburg–Frankfurt, each way. The report itself notes that the 1.9 factor is probably an overestimate for short trips,<sup><a href="#ref-6">[6]</a></sup> so the Frankfurt comparison is on the generous side for flying.</p>
    </div>
  </details>
</div>

## What it has added up to for me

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
      <th scope="row">Greenhouse gases avoided (CO<sub>2</sub>e) <sup><a href="#ref-1">[1]</a></sup></th>
      <td>~0.95 t</td>
      <td>~1.5 t</td>
    </tr>
    <tr>
      <th scope="row">Animals not bred or caught, adjusted for market effects <sup><a href="#ref-2">[2]</a></sup></th>
      <td colspan="2">24–110</td>
    </tr>
    <tr>
      <th scope="row" class="vegan-indent">upper figure, counted one-for-one <sup><a href="#ref-2">[2]</a></sup></th>
      <td colspan="2">~175</td>
    </tr>
    <tr>
      <th scope="row" class="vegan-indent">of which land animals (mostly chickens) <sup><a href="#ref-2">[2]</a></sup></th>
      <td colspan="2">~20</td>
    </tr>
  </tbody>
</table>
</div>

The animal estimate is for a year without meat and fish, so it is the same for both diets.<sup><a href="#ref-2">[2]</a>,<a href="#ref-4">[4]</a></sup> It does not count laying hens, male chicks or dairy animals, which means my vegan years are undercounted (more on this below). It is a per-person average and is not scaled to my size.

Since September 2018 that comes to about 11 t CO<sub>2</sub>e avoided (as of December 2026).<sup><a href="#ref-1">[1]</a></sup> For animals, the cautious figure is roughly 200 to 900 not bred or caught once market effects are allowed for. If every animal I did not eat were one fewer produced, it would be about 1,460, about 165 of them land animals.<sup><a href="#ref-2">[2]</a></sup> To me this is really significant.

<figure class="vegan-figure">
  <img src="/images/vegan-cumulative-emissions.png" alt="Line chart of cumulative diet emissions from September 2018 to the end of 2052. An average UK meat-eater diet reaches about 19 metric tons of CO2e by December 2026 and about 79 metric tons by 2052. My diet reaches about 8 metric tons by December 2026 and about 29 metric tons by 2052. The gap is about 11 metric tons so far and about 50 metric tons by 2052.">
  <figcaption>Cumulative emissions from what I eat, compared with the same years on an average UK meat-eater diet, both scaled to 1,800 kcal a day.<sup><a href="#ref-1">[1]</a></sup> Solid lines run from September 2018 to December 2026; dashed lines project to the end of 2052, the year I will (hopefully) turn 60, assuming my diet and the emissions per diet stay as they are today. Zero on the vertical axis is September 2018, when I became vegetarian, not my lifetime total. The roughly 26 years before that, from my birth in October 1992, would add about 60 t to both lines at the same meat-eater rate. That is a crude upper estimate, since it applies an adult's intake to my childhood, but it does not change the gap.</figcaption>
</figure>

If I keep eating this way, the gap grows from about 11 t today to about 50 t by the end of 2052.<sup><a href="#ref-1">[1]</a></sup> The projection is a straight line because it holds everything constant. If food production gets cleaner over those years, the gap may be smaller.

If 100 average UK meat-eaters switched to a vegan diet on 1 January 2027, together they would avoid about 167 t CO<sub>2</sub>e a year, which comes to about 4,300 t by the end of 2052.<sup><a href="#ref-1">[1]</a></sup> In flights, that is about 560 Gothenburg–Frankfurt round trips per passenger each year, or about 14,500 by the end of 2052.<sup><a href="#ref-6">[6]</a></sup> In animals, it is roughly 2,400 to 11,000 a year not bred or caught once market effects are allowed for, or 62,000 to 286,000 by the end of 2052.<sup><a href="#ref-2">[2]</a></sup>

<figure class="vegan-figure">
  <img src="/images/vegan-100-people-emissions.png" alt="Line chart of the cumulative diet emissions of 100 people from January 2027 to the end of 2052. On an average UK meat-eater diet they reach about 6,700 metric tons of CO2e; on a vegan diet about 2,300 metric tons. The gap at the end of 2052 is about 4,300 metric tons.">
  <figcaption>Cumulative diet emissions of 100 people from 1 January 2027 to the end of 2052, on an average UK meat-eater diet and on a vegan diet.<sup><a href="#ref-1">[1]</a></sup> These use the study's standard 2,000 kcal a day per person, not my 1,800, and the same assumption that emissions per diet stay as they are today.</figcaption>
</figure>

## Compared with flying

A vegan year for me (~1.5 t CO<sub>2</sub>e) is about half of one economy round trip Copenhagen–Los Angeles (~3.1 t), or about five round trips Gothenburg–Frankfurt (~0.30 t each), counting the flights' non-CO<sub>2</sub> warming effects.<sup><a href="#ref-1">[1]</a>,<a href="#ref-6">[6]</a></sup> Put the other way, the ~11 t so far is roughly 3.6 trips to Los Angeles and back.

Obviously I do not eat this way to cancel out my flying; I try to reduce both. Flying is the harder of the two in my job, since conferences and invited talks are part of how I share my work and hear about other people's. As a junior faculty member I have managed to keep my schedule to flying less than once per month, which has cost me many excellent opportunities, but it is something that is really important to me and my values. But it also means changing my diet is a no-brainer in comparison, even if this also costs me socially (however, if more people were vegan or flexitarian, it would not need to come with a social cost!).

## What these numbers mean

- **"Spared" means not bred or caught.** One person's demand does not reduce production one-for-one. That is why I give the range adjusted for market effects, 24–110 animals a year for the UK, ahead of the one-for-one figure of 175.<sup><a href="#ref-2">[2]</a></sup>
- **The animal figures are rough.** They come from a nonprofit that evaluates animal charities<sup><a href="#ref-2">[2]</a>,<a href="#ref-4">[4]</a></sup> and from a blog,<sup><a href="#ref-3">[3]</a></sup> not from peer-reviewed studies. Most of the count is fish and shellfish, which is the least certain part.<sup><a href="#ref-2">[2]</a></sup> A separate global estimate that counts only vertebrates arrives at about 105 a year for a fully plant-based diet, and its author calls it very rough.<sup><a href="#ref-4">[4]</a></sup>
- **Eggs and dairy are missing from the animal count.** The UK and US estimates are for a year without meat,<sup><a href="#ref-4">[4]</a></sup> and the US one says that it leaves out dairy cows, laying hens and male chicks.<sup><a href="#ref-3">[3]</a></sup> For a sense of scale on eggs, it takes about 6.3 chickens to make 1,000 eggs once male chicks and hens that die before laying are included (US data).<sup><a href="#ref-5">[5]</a></sup>
- **The figures use an average UK meat-eater.** Other countries differ. The same kind of estimate for the US gives 371 to 582 animals a year, most of them shellfish, fish caught for feed and bycatch, and about 25 of them land animals.<sup><a href="#ref-3">[3]</a></sup>
- **The diet figures are CO<sub>2</sub>-equivalent**, so they include methane and nitrous oxide, and they are standardized to 2,000 kcal a day. They are medians with wide uncertainty intervals; for vegans the 95% interval is 2.09 to 3.36 kg a day.<sup><a href="#ref-1">[1]</a></sup>
- **Greenhouse gases are only one dimension.** Land use is another: one estimate is that if everyone shifted to a plant-based diet, global agricultural land use would shrink from 4.1 to 1 billion hectares.<sup><a href="#ref-8">[8]</a></sup>
- **My pets are separate.** I share my life with a small dog and a cat. Feeding them probably adds around 0.8 t CO<sub>2</sub>e a year, though estimates range from about 0.3 t to well over 1 t depending on how much wet food they eat and how by-products are counted.<sup><a href="#ref-10">[10]</a>,<a href="#ref-11">[11]</a>,<a href="#ref-12">[12]</a></sup> I would have them whether or not I ate meat, so they do not change the diet comparison above, but people often ask about them and whether they are also vegan (they are not; I do not feel myself expert enough in dog and cat nutrition to work out vegan diets for them).

## Protein and nutrition

Protein is what most people ask about. I typically get 60–90 g a day, mostly from legumes, soy, grains, and nuts, plus the occasional vegan protein bar or shake. 

On nutrition more broadly, the Academy of Nutrition and Dietetics' position is that, in adults, appropriately planned vegetarian and vegan diets can be nutritionally adequate; the paper covers adults who are not pregnant or lactating.<sup><a href="#ref-9">[9]</a></sup> A reliable source of vitamin B12 is needed.<sup><a href="#ref-9">[9]</a></sup> I take a daily multivitamin for this that also covers iron and omega-3s.

## Cooking and recipes

Being vegan does not mean eating bland or boring food. If you are a meat-eater looking for some inspiration, there are many excellent vegan blogs and YouTube channels. One of my favorites is [Pick Up Limes](https://www.pickuplimes.com/), though many of my best recipes come from veganizing dishes I already made well before I went vegan.

## Eating vegan in Gothenburg

Though Gothenburg is a fish city, it is also very vegan-friendly and most places will have a vegan option. Some of my favorite restaurants and options:

- The vegan ramen at [Ramen-Ya](https://www.google.com/maps/search/?api=1&query=Ramen-Ya%20Linn%C3%A9platsen%20G%C3%B6teborg).
- [Silvis](https://www.google.com/maps/search/?api=1&query=Silvis%20Nordhemsgatan%2018%20G%C3%B6teborg), for Palestinian food.
- [SeaCup](https://www.google.com/maps/search/?api=1&query=SeaCup%20S%C3%B6rhallskajen%2016A%20G%C3%B6teborg) café, which usually has a vegan pasta and really lovely staff.
- [Julie's Café](https://www.google.com/maps/search/?api=1&query=Julie%27s%20Caf%C3%A9%20Karl%20Johansgatan%20122%20G%C3%B6teborg), especially for the amazing vegan cheeses.
- The three-course vegan option at [Sjöbaren Haga](https://www.google.com/maps/search/?api=1&query=Sj%C3%B6baren%20Haga%20Nygata%2025%20G%C3%B6teborg), for when you go with people who must eat fish.
- [Bar Bez Mleczny](https://www.google.com/maps/search/?api=1&query=Bar%20Bez%20Mleczny%20Kungsgatan%2010B%20G%C3%B6teborg), everything is vegan.
- The champagne at [Skanshof](https://www.google.com/maps/search/?api=1&query=Skanshof%20Haga%20Kyrkogata%2014%20G%C3%B6teborg), good vibes though the place as a whole does not serve many vegan options (the champagne is vegan, though).

There are more restaurants I like, these are just my favorites.

## References

<ol class="vegan-refs">
  <li id="ref-1">Scarborough P., Clark M., Cobiac L., Papier K., Knuppel A., Lynch J., Harrington R., Key T., Springmann M. (2023). Vegans, vegetarians, fish-eaters and meat-eaters in the UK show discrepant environmental impacts. <em>Nature Food</em> 4, 565–574. <a href="https://doi.org/10.1038/s43016-023-00795-w">https://doi.org/10.1038/s43016-023-00795-w</a></li>
  <li id="ref-2">Smith A. (2015). How many animals does a vegetarian save in the UK? Animal Charity Evaluators. <a href="https://web.archive.org/web/20241005001213/https://animalcharityevaluators.org/blog/how-many-animals-does-a-vegetarian-save-in-the-uk/">Archived copy, 5 October 2024</a> (original: https://animalcharityevaluators.org/blog/how-many-animals-does-a-vegetarian-save-in-the-uk/)</li>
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
