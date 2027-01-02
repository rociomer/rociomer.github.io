---
layout: single
permalink: /vegan/
title: "Being vegan"
excerpt: "The effect of being vegan on the environment."
author_profile: true
---

<link rel="stylesheet" href="/assets/css/vegan.css">

I was vegetarian from September 2018 to December 2020, and I have been vegan since January 2021. My reasons are ethical and environmental. For the record, I love the taste of meat (and most animal products), and I grew up with them; certain foods have so much significance for me. But the way these are produced right now means either (a) emissions and land use are low because the animals had to 'live' under atrocious conditions, or (b) the animals had what might be considered a good life but in turn their impact on the environment is significant and detrimental.<sup><a href="#ref-1">[1]</a>,<a href="#ref-2">[2]</a></sup> Similar things can be said about fish.<sup><a href="#ref-3">[3]</a></sup> It is not always easy socially and culturally, and I have not been perfect at it, but I do not expect to go back unless the way meat, dairy, and fish are produced changes in a major way. I wanted to share some of my thoughts around this here.

## What would a few vegan days a week do?

Eating vegan does not have to be all or nothing. Move the slider to see what a given number of vegan days a week would add up to over a year.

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
      <div class="vegan-calc__label">CO<sub>2</sub>e avoided per year <sup><a href="#ref-4">[4]</a></sup></div>
      <div class="vegan-calc__value" id="vegan-co2">about 710 kg</div>
    </div>
    <div class="vegan-calc__card">
      <div class="vegan-calc__label">Vertebrates spared per year <sup><a href="#ref-5">[5]</a></sup><a href="#vegan-note-animals" class="vegan-fn" aria-label="Footnote on the animal figure">*</a></div>
      <div class="vegan-calc__value" id="vegan-animals">about 45</div>
      <div class="vegan-calc__detail" id="vegan-land">one-for-one; about 5 land animals (~4 after market effects), rest fish</div>
    </div>
    <div class="vegan-calc__card">
      <div class="vegan-calc__label">Same emissions as <sup><a href="#ref-6">[6]</a></sup></div>
      <div class="vegan-calc__value" id="vegan-flights">about 3.2</div>
      <div class="vegan-calc__detail">Gothenburg–Frankfurt economy round trips</div>
    </div>
  </div>

  <noscript><p class="vegan-calc__note">The calculator needs JavaScript. Without it, the default shown is 3 vegan days a week for a medium meat-eater; the formulas are below.</p></noscript>

  <p class="vegan-calc__note" id="vegan-note-animals">* The animal figures use a global per-person average for a year on a plant-based diet (about 105 vertebrates: roughly 12 land animals, 14 farmed fish, and 79 wild-caught fish), counted one-for-one.<sup><a href="#ref-5">[5]</a></sup> Because one person eating less does not reduce production one-for-one, economic supply-elasticity estimates put the net reduction at roughly 68–76% for beef, pork, and chicken,<sup><a href="#ref-7">[7]</a></sup> which brings the land-animal figure to about 9 a year; market effects for fish are much less certain. I keep the animal figures the same for all three diets: I have no sourced breakdown by how much meat someone eats, so they are probably too high for low meat-eaters and too low for high meat-eaters.</p>

  <details class="vegan-details">
    <summary>How this is calculated</summary>
    <div class="vegan-details__body">
      <p><strong>Diet emissions.</strong> Median daily greenhouse gas emissions by diet group, in kg CO<sub>2</sub>e standardized to 2,000 kcal a day, from a study of 55,504 people in the UK:<sup><a href="#ref-4">[4]</a></sup></p>
      <ul>
        <li>Vegan: 2.47</li>
        <li>Vegetarian: 4.16</li>
        <li>Low meat-eater (under 50 g of meat a day): 5.37</li>
        <li>Medium meat-eater (50–99 g a day): 7.04</li>
        <li>High meat-eater (100 g or more a day): 10.24</li>
      </ul>
      <p>The food-level footprints behind those figures come from a review of 570 life-cycle assessments covering more than 38,000 farms in 119 countries.<sup><a href="#ref-4">[4]</a>,<a href="#ref-8">[8]</a></sup></p>
      <p><strong>Calculator.</strong></p>
      <ul>
        <li>CO<sub>2</sub>e avoided per year = (current diet − 2.47) × 365 × (vegan days ÷ 7). For a medium meat-eater at 7 days: (7.04 − 2.47) × 365 ≈ 1,668 kg.</li>
        <li>Vertebrates per year = 105 × (vegan days ÷ 7) counted one-for-one, of which 12 × (vegan days ÷ 7) are land animals (about 9 × (vegan days ÷ 7) after a ~75% supply-elasticity adjustment for land meat).<sup><a href="#ref-5">[5]</a>,<a href="#ref-7">[7]</a></sup></li>
        <li>Flight equivalent = CO<sub>2</sub>e avoided ÷ 220 kg per Gothenburg–Frankfurt round trip.</li>
        <li>The calculator uses 2,000 kcal a day. Results are rounded (to the nearest 10 kg, 0.1 t, 5 vertebrates, whole land animal, and 0.1 trips) because the inputs do not support more precision than that.</li>
      </ul>
      <p><strong>My own numbers.</strong> The same daily figures, multiplied by 0.9 for my roughly 1,800 kcal a day and by 365: (7.04 − 4.16) for a vegetarian year and (7.04 − 2.47) for a vegan year. The total covers 28 vegetarian months and 72 vegan months. Animals: about 105 vertebrates a year counted one-for-one (about 12 land animals, or roughly 9 after market effects) over the same 100 months.<sup><a href="#ref-4">[4]</a>,<a href="#ref-5">[5]</a>,<a href="#ref-7">[7]</a></sup></p>
      <p><strong>Flights.</strong> 127 g CO<sub>2</sub>e per passenger-km for a scheduled economy flight, from Chalmers' <em>travelandclimate.org</em> methodology (Version 4.0): direct fuel combustion (~64 g CO<sub>2</sub>) plus 16 g upstream fuel emissions and 47 g non-CO<sub>2</sub> high-altitude effects (using a 1.7× GWP<sub>100</sub> multiplier).<sup><a href="#ref-6">[6]</a></sup> The distances are my own great-circle estimates: about 9,000 km Copenhagen–Los Angeles (~2.3 t round trip) and about 880 km Gothenburg–Frankfurt (~220 kg round trip), each way. As the report notes, applying a single global average non-CO<sub>2</sub> multiplier likely overstates short-haul flights somewhat and understates very long-haul flights.<sup><a href="#ref-6">[6]</a></sup></p>
    </div>
  </details>
</div>

## What it has added up to for me

Per year, compared with an average UK meat-eater for emissions<sup><a href="#ref-4">[4]</a></sup> (scaled to my roughly 1,800 kcal a day) and a global per-person average for vertebrate counts:<sup><a href="#ref-5">[5]</a>,<a href="#ref-7">[7]</a></sup>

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
      <th scope="row">Greenhouse gases avoided (CO<sub>2</sub>e) <sup><a href="#ref-4">[4]</a></sup></th>
      <td>~0.95 t</td>
      <td>~1.5 t</td>
    </tr>
    <tr>
      <th scope="row">Vertebrates not bred or caught, counted one-for-one <sup><a href="#ref-5">[5]</a></sup></th>
      <td colspan="2">~105</td>
    </tr>
    <tr>
      <th scope="row" class="vegan-indent">of which land animals <sup><a href="#ref-5">[5]</a></sup></th>
      <td colspan="2">~12</td>
    </tr>
    <tr>
      <th scope="row" class="vegan-indent">land animals, adjusted for market effects (~75%) <sup><a href="#ref-7">[7]</a></sup></th>
      <td colspan="2">~9</td>
    </tr>
  </tbody>
</table>
</div>

The animal estimate is for a year without meat and fish, so it is the same for both diets.<sup><a href="#ref-5">[5]</a></sup> It does not count laying hens, male chicks, or dairy animals, which means my vegan years are undercounted (more on this below). It is a global per-person average and is not scaled to my size.

Since September 2018 that comes to about 11 t CO<sub>2</sub>e avoided (as of December 2026).<sup><a href="#ref-4">[4]</a></sup> For animals, that is about 875 vertebrates counted one-for-one—roughly 100 land animals (about 75 after market effects for meat) and the rest wild-caught and farmed fish.<sup><a href="#ref-5">[5]</a>,<a href="#ref-7">[7]</a></sup> To me this is really significant.

<figure class="vegan-figure">
  <img src="/images/vegan-cumulative-emissions.png" alt="Line chart of cumulative diet emissions from September 2018 to the end of 2052. An average UK meat-eater diet reaches about 19 metric tons of CO2e by December 2026 and about 79 metric tons by 2052. My diet reaches about 8 metric tons by December 2026 and about 29 metric tons by 2052. The gap is about 11 metric tons so far and about 50 metric tons by 2052.">
  <figcaption>Cumulative emissions from what I eat, compared with the same years on an average UK meat-eater diet, both scaled to 1,800 kcal a day.<sup><a href="#ref-4">[4]</a></sup> Solid lines run from September 2018 to December 2026; dashed lines project to the end of 2052, the year I will (hopefully) turn 60, assuming my diet and the emissions per diet stay as they are today. Zero on the vertical axis is September 2018, when I became vegetarian. The roughly 26 years before that, from my birth in October 1992, would add about 60 t to both lines at the same meat-eater rate (a crude upper estimate, since it uses an adult's intake to my childhood).</figcaption>
</figure>

If I keep eating this way, the gap grows from about 11 t today to about 50 t by the end of 2052.<sup><a href="#ref-4">[4]</a></sup> The projection is a straight line because it holds everything constant. If food production gets cleaner over those years, the gap may be smaller.

If 100 average UK meat-eaters switched to a vegan diet on 1 January 2027, together they would avoid about 167 t CO<sub>2</sub>e a year, which comes to about 4,300 t by the end of 2052.<sup><a href="#ref-4">[4]</a></sup> In flights, that is about 760 Gothenburg–Frankfurt round trips per passenger each year, or about 19,700 by the end of 2052.<sup><a href="#ref-6">[6]</a></sup> In animals, it is roughly 10,500 vertebrates a year counted one-for-one (about 1,200 land animals, or ~900 after market effects), adding up to roughly 273,000 by the end of 2052 (about 31,000 land animals one-for-one, or ~23,000 after market effects).<sup><a href="#ref-5">[5]</a>,<a href="#ref-7">[7]</a></sup>

<figure class="vegan-figure">
  <img src="/images/vegan-100-people-emissions.png" alt="Line chart of the cumulative diet emissions of 100 people from January 2027 to the end of 2052. On an average UK meat-eater diet they reach about 6,700 metric tons of CO2e; on a vegan diet about 2,300 metric tons. The gap at the end of 2052 is about 4,300 metric tons.">
  <figcaption>Cumulative diet emissions of 100 people from 1 January 2027 to the end of 2052, on an average UK meat-eater diet and on a vegan diet.<sup><a href="#ref-4">[4]</a></sup> These use the study's standard 2,000 kcal a day per person, not my 1,800, and the same assumption that emissions per diet stay as they are today.</figcaption>
</figure>

## Why vegan rather than vegetarian?

I was vegetarian for over two years before going vegan, and at the time it felt like most of the job was already done. Looking more closely at the numbers changed my mind on both environmental and welfare grounds.

On emissions, cutting out meat gets you roughly two-thirds of the way, not all of it: in the UK cohort, a vegan diet (2.47 kg CO<sub>2</sub>e a day) has about 41% lower greenhouse gas emissions than a vegetarian one (4.16 kg a day), and scores lowest across all five measured indicators (emissions, land use, water use, eutrophication, and biodiversity).<sup><a href="#ref-4">[4]</a></sup> Dairy—especially cheese—is the main reason. Cheese concentrates roughly ten liters of milk per kilogram, giving it a global average carbon footprint (~23.9 kg CO<sub>2</sub>e/kg) and land use (~88 m<sup>2</sup>/kg) higher than pork or chicken, while cow's milk (~3.15 kg CO<sub>2</sub>e/L; ~8.9 m<sup>2</sup>/L) generates roughly three times the emissions and an order of magnitude more land use than soy or oat milk (~0.9–1.0 kg CO<sub>2</sub>e/L; ~0.7 m<sup>2</sup>/L for soy milk).<sup><a href="#ref-8">[8]</a></sup> An independent French cohort study finds the same clear gap between vegetarian and vegan diets on emissions and land use even after accounting for organic versus conventional farming.<sup><a href="#ref-9">[9]</a></sup>

On animal welfare, vegetarianism does not avoid slaughter or intensive confinement. Producing 1,000 eggs requires about 6.3 chickens once day-old male chicks and hens that die before laying are counted (US data),<sup><a href="#ref-10">[10]</a></sup> and a life-cycle framework integrating animal welfare ranks eggs right alongside chicken meat among the highest welfare burdens per unit of food.<sup><a href="#ref-11">[11]</a></sup> Even in cage-free systems, the European Food Safety Authority documents widespread keel bone fractures and other welfare problems in laying hens.<sup><a href="#ref-12">[12]</a></sup> Dairy is likewise tied directly to slaughter: high-producing dairy cows have an average productive lifespan of only 3 to 4 years after their first calving—a fraction of their natural lifespan—before being culled, largely for lameness, mastitis, or reproductive failure,<sup><a href="#ref-13">[13]</a></sup> while male and other non-replacement ("surplus") calves are separated from their mothers and typically raised for veal or beef, or killed young.<sup><a href="#ref-14">[14]</a></sup>

## Compared with flying

A vegan year for me (~1.5 t CO<sub>2</sub>e) is about two-thirds of one economy round trip Copenhagen–Los Angeles (~2.3 t), or nearly seven round trips Gothenburg–Frankfurt (~0.22 t each), counting upstream fuel emissions and non-CO<sub>2</sub> high-altitude warming effects.<sup><a href="#ref-4">[4]</a>,<a href="#ref-6">[6]</a></sup> Put the other way, the ~11 t so far is roughly 4.9 trips to Los Angeles and back.

Obviously I do not eat this way to cancel out my flying; I try to reduce both. Flying is the harder of the two in my job, since conferences and invited talks are part of how I share my work and hear about other people's. As a junior faculty member I have managed to keep my schedule to flying less than once per month, which has cost me many excellent opportunities, but it is something that is really important to me and my values. But it also means changing my diet is a no-brainer in comparison, even if this also costs me socially (however, if more people were vegan or flexitarian, it would not need to come with a social cost!).

## What these numbers mean

- One person's demand does not reduce production one-for-one. Economic supply-elasticity estimates put the net production reduction at roughly 0.68 lb for beef, 0.74 lb for pork, and 0.76 lb for chicken per pound avoided;<sup><a href="#ref-7">[7]</a></sup> market effects for wild-caught and farmed fish are far harder to pin down.
- The per-person animal estimate (~105 vertebrates a year: roughly 12 land animals, 14 farmed fish, and 79 wild-caught fish) comes from a nonprofit synthesis of FAO and fishery data, not a peer-reviewed study, and its author calls it very rough.<sup><a href="#ref-5">[5]</a></sup> Most of the count is fish, which is the least certain part; a peer-reviewed global assessment estimates that 1.1 to 2.2 trillion wild fishes are caught each year, with more than half reduced to fishmeal and fish oil for aquaculture and livestock feed.<sup><a href="#ref-3">[3]</a></sup>
- As noted above, eggs and dairy are (unfortunately) missing from the vertebrate count here—leaving out laying hens, day-old male chicks, dairy cows, and surplus calves—so the vegan years are undercounted.<sup><a href="#ref-10">[10]</a>,<a href="#ref-13">[13]</a>,<a href="#ref-14">[14]</a></sup>
- The diet emission figures come from a UK cohort (and the vertebrate count is a global average), so numbers will differ by country. The emissions are CO<sub>2</sub>-equivalent, so they include methane and nitrous oxide, and they are standardized to 2,000 kcal a day. They are medians with wide uncertainty intervals; for vegans the 95% interval is 2.09 to 3.36 kg a day.<sup><a href="#ref-4">[4]</a></sup>
- Greenhouse gases are only one dimension. In the same UK cohort, vegan diets had roughly 75% lower emissions and land use, 54% lower water use, 73% lower water pollution (eutrophication), and 66% lower biodiversity impact than high meat-eaters.<sup><a href="#ref-4">[4]</a></sup> Globally, shifting to plant-based diets would shrink agricultural land use by about 76%—roughly 3.1 billion hectares, from around 4.1 to 1 billion hectares.<sup><a href="#ref-8">[8]</a></sup> Letting native ecosystems regrow on spared land adds a "double climate dividend": in high-income nations alone, shifting to plant-rich diets could cut agricultural emissions by roughly 61% while sequestering up to ~98 Gt CO<sub>2</sub>e as vegetation recovers.<sup><a href="#ref-15">[15]</a></sup>
- Finally, I share my life with a small dog and a cat. Feeding them probably adds on the order of 0.3 to 1 t CO<sub>2</sub>e a year depending on how much wet versus dry food they eat and how animal by-products are allocated (wet food carries a much larger footprint than dry kibble, and economic allocation of by-products lowers the estimate relative to prime meat).<sup><a href="#ref-16">[16]</a>,<a href="#ref-17">[17]</a></sup> I would have them whether or not I ate meat, so they do not change the diet comparison above, but people often ask about them and whether they are also vegan (they are not; I do not feel myself expert enough in dog and cat nutrition to work out vegan diets for them).

## Protein and nutrition

Many people ask me how I get enough protein, which I find funny because this is (for me) the least challenging part of being vegan. I typically get 60–90 g a day, mostly from legumes, soy, grains, and nuts, plus the occasional vegan protein bar or shake. Reviews of plant-based diets confirm that adults eating a normal variety of plant foods readily meet both total protein and essential amino acid requirements.<sup><a href="#ref-18">[18]</a></sup>

On nutrition and health more broadly, the Academy of Nutrition and Dietetics' 2025 position paper concludes that, in non-pregnant, non-lactating adults, appropriately planned vegetarian and vegan diets are nutritionally adequate and are associated with a lower risk of cardiometabolic diseases such as cardiovascular disease and type 2 diabetes.<sup><a href="#ref-19">[19]</a></sup> A 2024 umbrella review of meta-analyses similarly finds associations with healthier lipid profiles, better glycemic control, and lower risks of ischemic heart disease and several cancers.<sup><a href="#ref-20">[20]</a></sup> Closer to home, the Nordic Nutrition Recommendations 2023—which explicitly integrate health and environmental sustainability and underpin Sweden's 2025 national dietary guidelines—recommend a predominantly plant-based diet rich in legumes, capping red meat at 350 g (cooked) a week and using fortified plant-based alternatives when replacing dairy.<sup><a href="#ref-21">[21]</a></sup> A reliable source of vitamin B12 is of course needed;<sup><a href="#ref-19">[19]</a></sup> I take a daily multivitamin for this that also covers iron, vitamin D (I live in Sweden), and omega-3s.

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

There are more restaurants I like, these are just my favorites.

## References

<ol class="vegan-refs">
  <li id="ref-1">Hayek M. N., Garrett R. D. (2018). Nationwide shift to grass-fed beef requires larger cattle population. <em>Environmental Research Letters</em> 13, 084005. <a href="https://doi.org/10.1088/1748-9326/aad401">https://doi.org/10.1088/1748-9326/aad401</a></li>
  <li id="ref-2">Bartlett H., Zanella M., Kaori B., Sabei L., Araujo M. S., de Paula T. M., Zanella A. J., Holmes M. A., Wood J. L. N., Balmford A. (2024). Trade-offs in the externalities of pig production are not inevitable. <em>Nature Food</em> 5, 312–322. <a href="https://doi.org/10.1038/s43016-024-00921-2">https://doi.org/10.1038/s43016-024-00921-2</a></li>
  <li id="ref-3">Mood A., Brooke P. (2024). Estimating global numbers of fishes caught from the wild annually from 2000 to 2019. <em>Animal Welfare</em> 33, e6. <a href="https://doi.org/10.1017/awf.2024.7">https://doi.org/10.1017/awf.2024.7</a></li>
  <li id="ref-4">Scarborough P., Clark M., Cobiac L., Papier K., Knuppel A., Lynch J., Harrington R., Key T., Springmann M. (2023). Vegans, vegetarians, fish-eaters and meat-eaters in the UK show discrepant environmental impacts. <em>Nature Food</em> 4, 565–574. <a href="https://doi.org/10.1038/s43016-023-00795-w">https://doi.org/10.1038/s43016-023-00795-w</a></li>
  <li id="ref-5">Salazar M. (2021). Effects of Diet Choices. Animal Charity Evaluators. <a href="https://animalcharityevaluators.org/wp-content/uploads/2024/09/Effects-of-Diet-Choices.pdf">https://animalcharityevaluators.org/wp-content/uploads/2024/09/Effects-of-Diet-Choices.pdf</a></li>
  <li id="ref-6">Larsson J., Månsson E. (2024). Methodology Report for www.travelandclimate.org – Version 4.0. Chalmers University of Technology. <a href="https://travelandclimate.org/methodology">https://travelandclimate.org/methodology</a></li>
  <li id="ref-7">Norwood F. B., Lusk J. L. (2011). <em>Compassion, by the Pound: The Economics of Farm Animal Welfare</em>. Oxford University Press. ISBN 978-0-19-955116-3.</li>
  <li id="ref-8">Poore J., Nemecek T. (2018). Reducing food's environmental impacts through producers and consumers. <em>Science</em> 360, 987–992. <a href="https://doi.org/10.1126/science.aaq0216">https://doi.org/10.1126/science.aaq0216</a></li>
  <li id="ref-9">Rabès A., Seconda L., Langevin B., Allès B., Touvier M., Hercberg S., Lairon D., Baudry J., Pointereau P., Kesse-Guyot E. (2020). Greenhouse gas emissions, energy demand and land use associated with omnivorous, pesco-vegetarian, vegetarian, and vegan diets accounting for farming practices. <em>Sustainable Production and Consumption</em> 22, 138–146. <a href="https://doi.org/10.1016/j.spc.2020.02.010">https://doi.org/10.1016/j.spc.2020.02.010</a></li>
  <li id="ref-10">Cleveland D. A., Gee Q., Horn A., Weichert L., Blancho M. (2021). How many chickens does it take to make an egg? Animal welfare and environmental benefits of replacing eggs with plant foods at the University of California, and beyond. <em>Agriculture and Human Values</em> 38, 157–174. <a href="https://doi.org/10.1007/s10460-020-10148-z">https://doi.org/10.1007/s10460-020-10148-z</a> (<a href="https://cleveland.faculty.es.ucsb.edu/CV/2021_cleveland_et_al_how_many_chickens.pdf">PDF</a>)</li>
  <li id="ref-11">Scherer L., Tomasik B., Rueda O., Pfister S. (2018). Framework for integrating animal welfare into life cycle sustainability assessment. <em>The International Journal of Life Cycle Assessment</em> 23, 1476–1490. <a href="https://doi.org/10.1007/s11367-017-1420-x">https://doi.org/10.1007/s11367-017-1420-x</a></li>
  <li id="ref-12">EFSA AHAW Panel (2023). Welfare of laying hens on farm. <em>EFSA Journal</em> 21(2), e07789. <a href="https://doi.org/10.2903/j.efsa.2023.7789">https://doi.org/10.2903/j.efsa.2023.7789</a></li>
  <li id="ref-13">De Vries A., Marcondes M. I. (2020). Review: Overview of factors affecting productive lifespan of dairy cows. <em>Animal</em> 14(S1), s155–s164. <a href="https://doi.org/10.1017/S1751731119003264">https://doi.org/10.1017/S1751731119003264</a></li>
  <li id="ref-14">Bolton S. E., von Keyserlingk M. A. G. (2021). The Dispensable Surplus Dairy Calf: Is This Issue a "Wicked Problem" and Where Do We Go From Here? <em>Frontiers in Veterinary Science</em> 8, 660934. <a href="https://doi.org/10.3389/fvets.2021.660934">https://doi.org/10.3389/fvets.2021.660934</a></li>
  <li id="ref-15">Sun Z., Scherer L., Tukker A., Spawn-Lee S. A., Bruckner M., Gibbs H. K., Behrens P. (2022). Dietary change in high-income nations alone can lead to substantial double climate dividend. <em>Nature Food</em> 3, 29–37. <a href="https://doi.org/10.1038/s43016-021-00431-5">https://doi.org/10.1038/s43016-021-00431-5</a></li>
  <li id="ref-16">Pedrinelli V., Teixeira F. A., Queiroz M. R., Brunetto M. A. (2022). Environmental impact of diets for dogs and cats. <em>Scientific Reports</em> 12, 18510. <a href="https://doi.org/10.1038/s41598-022-22631-0">https://doi.org/10.1038/s41598-022-22631-0</a></li>
  <li id="ref-17">Alexander P., Berri A., Moran D., Reay D., Rounsevell M. D. (2020). The global environmental paw print of pet food. <em>Global Environmental Change</em> 65, 102153. <a href="https://doi.org/10.1016/j.gloenvcha.2020.102153">https://doi.org/10.1016/j.gloenvcha.2020.102153</a></li>
  <li id="ref-18">Mariotti F., Gardner C. D. (2019). Dietary Protein and Amino Acids in Vegetarian Diets—A Review. <em>Nutrients</em> 11(11), 2661. <a href="https://doi.org/10.3390/nu11112661">https://doi.org/10.3390/nu11112661</a></li>
  <li id="ref-19">Raj S., Guest N. S., Landry M. J., Mangels A. R., Pawlak R., Rozga M. (2025). Vegetarian Dietary Patterns for Adults: A Position Paper of the Academy of Nutrition and Dietetics. <em>Journal of the Academy of Nutrition and Dietetics</em> 125(6), 831–846. <a href="https://doi.org/10.1016/j.jand.2025.02.002">https://doi.org/10.1016/j.jand.2025.02.002</a></li>
  <li id="ref-20">Capodici A., Mocciaro G., Gori D., Landry M. J., Masini A., Sanmarchi F., Fiore M., Coa A. A., Castagna G., Gardner C. D., Guaraldi F. (2024). Cardiovascular health and cancer risk associated with plant based diets: An umbrella review. <em>PLoS ONE</em> 19(5), e0300711. <a href="https://doi.org/10.1371/journal.pone.0300711">https://doi.org/10.1371/journal.pone.0300711</a></li>
  <li id="ref-21">Blomhoff R., Andersen R., Arnesen E. K., Christensen J. J., Eneroth H., Erkkola M., Gudanaviciene I., Halldorsson T. I., Høyer-Lund A., Lemming E. W., Meltzer H. M., Pitsi T., Siksna I., Thorsdottir I., Trolle E. (2023). <em>Nordic Nutrition Recommendations 2023: Integrating Environmental Aspects</em>. Nordic Council of Ministers. <a href="https://doi.org/10.6027/nord2023-003">https://doi.org/10.6027/nord2023-003</a></li>
</ol>

<script src="/assets/js/vegan-calculator.js" defer></script>
