# Generates the four chapter-wise tests of Renewable Energy Sources and Storage Devices:
#   data/tnpsc-ae-renewable-ch1.js … ch4.js — 30 questions · 45 marks · 30 minutes each.
# Syllabus: TNPSC / TNEB AE (Electrical) Unit X — renewable energy sources and features, solar radiation spectrum,
#   radiation measurement, solar PV cell, microhydel, wind energy (patterns, data, site selection, generators),
#   fuel cells, batteries and supercapacitors.
# New questions in the exam's style (mostly short theory + easy calculator-free numericals + figure questions), no repeats of tests already on the site.
# Q(question, correct, wrong1, wrong2, wrong3, explanation, fig=name)  -> options shuffled
# Explanation markup: _{x} ^{x}, \n new line, ==answer== highlight, "Tip:" line, "• point" lines -> Quick recap box.
# Usage: python3 tools/gen-tnpsc-ae-renewable-ch.py data
import json, random, re, html, sys, os, importlib.util
from collections import Counter

CHAPTERS = []
def chapter(n, title, topics): CHAPTERS.append({"n": n, "title": title, "topics": topics, "qs": []})
def Q(q, c, w1, w2, w3, e, fig=None): CHAPTERS[-1]["qs"].append((q, [c, w1, w2, w3], e, fig, None))
def QF(q, opts, ci, e, fig=None):
    o = list(opts); c = o.pop(ci); CHAPTERS[-1]["qs"].append((q, [c] + o, e, fig, None))


# ============================================================ Chapter 1
chapter(1, "Renewable Energy Sources, Solar Radiation & its Measurement",
        "renewable energy sources and their features, the sun and the solar radiation spectrum, solar angles, air mass and solar radiation measuring instruments")

Q("The sun is at an altitude angle α = 60° as shown. The zenith angle θ_{z} and the air mass are respectively",
  "30° and about 1.15", "60° and 2", "30° and 2", "60° and about 1.15",
  "θ_{z} = 90° − α = 90° − 60° = 30°.\n"
  "Air mass m = 1/cos θ_{z} = 1/cos 30° = 2/√3 ≈ 1.15.\n"
  "Answer: ==30° and about 1.15==.\n"
  "• θ_{z} + α = 90°\n• Air mass = 1/cos θ_{z} (AM 1 when the sun is overhead)", fig="c1_angles")

Q("Beam radiation of 1000 W/m^{2} (measured normal to the rays) falls on a horizontal collector at a zenith angle of 60°, as shown. The beam radiation received per square metre of the collector is",
  "500 W/m^{2}", "866 W/m^{2}", "1000 W/m^{2}", "2000 W/m^{2}",
  "Beam on a horizontal surface I_{bh} = I_{bn} cos θ_{z} = 1000 × cos 60° = 1000 × 0.5 = ==500 W/m^{2}==.\n"
  "The same beam spreads over a larger area when it falls slantwise.\n"
  "• I_{bh} = I_{bn} cos θ_{z}\n• Maximum collection when the surface faces the sun directly", fig="c1_horiz")

Q("The hourly average solar irradiance on a horizontal surface on a clear day is shown. The total solar energy received during the day is",
  "4 kWh/m^{2}", "700 Wh/m^{2}", "40 kWh/m^{2}", "3.5 kWh/m^{2}",
  "Each bar lasts 1 hour, so energy = sum of the bar values × 1 h.\n"
  "100 + 250 + 400 + 550 + 700 + 700 + 550 + 400 + 250 + 100 = 4000 Wh/m^{2} = ==4 kWh/m^{2}==.\n"
  "• Energy (Wh/m^{2}) = irradiance (W/m^{2}) × time (h)\n• 4 kWh/m^{2}/day is also called 4 peak sun hours", fig="c1_daily")

Q("The variation of extraterrestrial solar radiation over a year is shown. The maximum at point P occurs in early January because",
  "the earth is nearest to the sun at that time", "the sun is overhead at the equator then",
  "the days are longest in January", "the solar declination is +23.45° then",
  "The earth's orbit is slightly elliptical. In early January ==the earth is nearest to the sun (perihelion)==, so the radiation outside the atmosphere is the highest (about 1412 W/m^{2}).\n"
  "In early July (aphelion) it is the lowest (about 1322 W/m^{2}).\n"
  "• Extraterrestrial radiation varies by about ±3.3 % around 1367 W/m^{2}\n• Seasons are caused by the tilt of the earth's axis, not by this distance", fig="c1_ext")

Q("Which of the following renewable sources is NOT affected by the weather or the time of day?",
  "Geothermal energy", "Solar energy", "Wind energy", "Wave energy",
  "==Geothermal energy== comes from the heat inside the earth and is available all the time, so it can supply base load.\n"
  "Solar, wind and wave energy change with weather and time.\n"
  "• Geothermal → steady, base-load source\n• Solar and wind → intermittent, need storage")

Q("Wind energy is regarded as an indirect form of",
  "solar energy", "nuclear energy", "geothermal energy", "tidal energy",
  "Winds are set up by the uneven heating of the earth's surface by the sun, so wind is an ==indirect form of solar energy==.\n"
  "• Indirect solar: wind, hydro, biomass, wave, OTEC\n• Not solar: tidal (moon), geothermal (earth's heat), nuclear")

Q("Hydro power is also regarded as an indirect form of solar energy because",
  "the sun's heat drives evaporation and rainfall that fill the reservoirs", "sunlight heats the water in the turbine",
  "the sun's gravity creates the water head", "solar cells pump the water up",
  "The ==sun evaporates water, which falls as rain and fills rivers and reservoirs== (the hydrological cycle). So hydro power is ultimately solar energy.\n"
  "• Hydrological cycle: sun → evaporation → rain → rivers → reservoirs\n• Hydro, wind, biomass and waves are indirect solar energy")

Q("The sun radiates approximately like a black body at a temperature of about",
  "5800 K", "580 K", "58 000 K", "1367 K",
  "The sun's surface behaves like a black body at about ==5800 K (≈ 5762 K)==.\n"
  "Its core temperature is many millions of kelvin, where hydrogen fuses into helium.\n"
  "• Hotter body → peak at shorter wavelength (Wien's law)")

Q("The mean distance between the earth and the sun is about",
  "1.5 × 10^{8} km", "1.5 × 10^{6} km", "3.8 × 10^{5} km", "1.5 × 10^{10} km",
  "Mean earth–sun distance ≈ ==1.5 × 10^{8} km== (1 astronomical unit). Sunlight takes about 8.3 minutes to reach the earth.\n"
  "(3.8 × 10^{5} km is the earth–moon distance.)\n"
  "• 1 AU ≈ 1.5 × 10^{8} km\n• Earth–moon distance ≈ 3.84 × 10^{5} km")

Q("Most of the ultraviolet part of the solar radiation is absorbed in the atmosphere by",
  "ozone", "water vapour", "carbon dioxide", "nitrogen",
  "==Ozone (O_{3})== in the upper atmosphere absorbs most of the ultraviolet radiation.\n"
  "Water vapour and CO_{2} mainly absorb in the infrared bands.\n"
  "• UV → ozone\n• Infrared → H_{2}O and CO_{2}")

Q("Air mass is defined as the ratio of",
  "the path length of the sun's rays through the atmosphere to the path length when the sun is directly overhead",
  "the mass of air above the collector to the mass of the collector", "the beam radiation to the diffuse radiation",
  "the radiation outside the atmosphere to that at the ground",
  "Air mass m = ==actual path length of the beam through the atmosphere ÷ path length when the sun is at the zenith== (= 1/cos θ_{z}).\n"
  "• AM 0 → outside the atmosphere\n• AM 1 → sun overhead\n• AM 1.5 → standard for rating PV modules")

Q("The term 'AM 0' refers to solar radiation",
  "just outside the earth's atmosphere", "at sea level with the sun overhead",
  "at night", "at the standard test condition of PV modules",
  "AM 0 means zero air mass, i.e. radiation ==outside the earth's atmosphere==. It is used for rating solar cells for satellites.\n"
  "• AM 0 ≈ 1367 W/m^{2}\n• AM 1.5 ≈ 1000 W/m^{2} (terrestrial standard)")

Q("The solar declination angle is zero on",
  "the equinoxes (about 21 March and 22 September)", "21 June only", "21 December only", "1 January",
  "On the ==equinoxes== the sun is directly over the equator, so the declination δ = 0 and day and night are nearly equal everywhere.\n"
  "δ varies between +23.45° (21 June) and −23.45° (21 December).\n"
  "• Equinoxes → δ = 0°\n• 21 June → +23.45°, 21 December → −23.45°")

Q("The hour angle at 4:00 p.m. local solar time is",
  "+60°", "+45°", "−60°", "+240°",
  "The earth turns 15° per hour, and the hour angle is zero at solar noon (afternoon positive).\n"
  "At 4 p.m.: ω = 15° × (16 − 12) = ==+60°==.\n"
  "• ω = 15° × (solar time − 12)\n• Morning → negative, afternoon → positive")

Q("If the solar altitude angle is 40°, the solar zenith angle is",
  "50°", "40°", "130°", "80°",
  "Zenith angle θ_{z} = 90° − α = 90° − 40° = ==50°==.\n"
  "• Altitude: measured from the horizontal\n• Zenith angle: measured from the vertical")

Q("A fixed flat-plate solar panel at Chennai (latitude about 13° N) collects the most energy over a year when it faces south and is tilted at about",
  "13° to the horizontal", "45° to the horizontal", "90° (vertical)", "0° (flat)",
  "For maximum yearly collection, a fixed collector is tilted at an angle ==equal to the latitude of the place (≈ 13°)==, facing the equator (south in the northern hemisphere).\n"
  "• Winter: tilt ≈ latitude + 15°\n• Summer: tilt ≈ latitude − 15°")

Q("The Ångström compensation pyrheliometer measures beam radiation by",
  "electrically heating a shaded metal strip until its temperature equals that of an identical strip exposed to the sun",
  "counting the hours of bright sunshine on a card", "measuring the current of a silicon cell",
  "measuring the expansion of mercury",
  "It has two identical blackened strips: one is exposed to the sun, the other is shaded and ==heated electrically until both are at the same temperature==. The electrical power then equals the absorbed solar power.\n"
  "• It is an absolute (standard) instrument used to calibrate others")

Q("A thermopile pyranometer is covered with one or two glass domes mainly to",
  "pass short-wave solar radiation and block long-wave radiation, wind and dust", "focus the sunlight on to a point",
  "store heat during cloudy periods", "measure the wind speed at the same time",
  "The glass domes ==transmit the short-wave solar radiation (0.3–3 μm) but cut out long-wave radiation and shield the sensor from wind, rain and dust==.\n"
  "• Pyranometer → global (or, with shading ring, diffuse) radiation\n• Pyrheliometer → beam radiation")

Q("Compared with a thermopile pyranometer, a silicon-cell (photovoltaic) pyranometer has the disadvantage that",
  "its spectral response is not uniform over the whole solar spectrum", "it is very slow to respond",
  "it needs mains power to work", "it cannot be used on a horizontal surface",
  "A silicon cell responds only to wavelengths up to about 1.1 μm and not equally at all wavelengths, so it has a ==non-uniform spectral response==. It is cheap and fast, but less accurate than a thermopile sensor.\n"
  "• Thermopile sensor → flat spectral response, accurate\n• Silicon-cell sensor → cheap, fast, but spectrally selective")

Q("The fraction of diffuse radiation in the global radiation is highest on",
  "a heavily overcast (cloudy) day", "a clear, dry summer day at noon",
  "a clear day at high altitude", "the day of the summer solstice",
  "On an ==overcast day== almost all the radiation reaching the ground is scattered by clouds, so nearly all of it is diffuse.\n"
  "On a clear day the beam component is dominant.\n"
  "• Clear day → mostly beam radiation\n• Overcast day → almost all diffuse radiation")

Q("A surface of 2 m^{2} receives a steady solar irradiance of 800 W/m^{2} for 3 hours. The solar energy falling on it is",
  "4.8 kWh", "1.6 kWh", "2.4 kWh", "4800 kWh",
  "Power = 800 × 2 = 1600 W. Energy = 1600 W × 3 h = 4800 Wh = ==4.8 kWh==.\n"
  "• Energy = irradiance × area × time")

Q("A place receives a daily solar insolation of 5 kWh/m^{2}. In MJ/m^{2} this is",
  "18 MJ/m^{2}", "5 MJ/m^{2}", "3.6 MJ/m^{2}", "1.39 MJ/m^{2}",
  "1 kWh = 3.6 MJ, so 5 kWh/m^{2} = 5 × 3.6 = ==18 MJ/m^{2}==.\n"
  "• 1 kWh = 3.6 MJ")

Q("An irradiance of 1 kW/m^{2} expressed in mW/cm^{2} is",
  "100 mW/cm^{2}", "10 mW/cm^{2}", "1000 mW/cm^{2}", "1 mW/cm^{2}",
  "1 kW/m^{2} = 10^{6} mW ÷ 10^{4} cm^{2} = ==100 mW/cm^{2}==.\n"
  "• 1 m^{2} = 10^{4} cm^{2}")

Q("When local clock time (IST) is converted to local solar time, the two corrections applied are",
  "the longitude correction (4 minutes per degree) and the equation of time", "the latitude and the altitude corrections",
  "the declination and the hour angle", "the air-mass and the albedo corrections",
  "Solar time = standard time ± 4 (L_{st} − L_{loc}) minutes + E. So the ==longitude correction (4 min per degree) and the equation of time E== are applied.\n"
  "• The earth turns 1° in 4 minutes")

Q("IST is based on the 82.5° E meridian. For a place at 80.5° E longitude, the longitude correction to obtain local solar time is",
  "8 minutes (solar time is behind IST)", "8 minutes (solar time is ahead of IST)", "2 minutes", "30 minutes",
  "Difference = 82.5° − 80.5° = 2°. Correction = 4 min × 2 = 8 min.\n"
  "The place is west of 82.5° E, so the sun reaches noon later → solar time is ==8 minutes behind IST==.\n"
  "• 4 minutes per degree of longitude\n• West of the standard meridian → solar time behind")

Q("For an ocean thermal energy conversion (OTEC) plant to work, the minimum temperature difference between the warm surface water and the cold deep water should be about",
  "20 °C", "2 °C", "100 °C", "300 °C",
  "OTEC needs a temperature difference of ==about 20 °C or more==, which is found in tropical seas between the surface and a depth of about 1000 m. Because the difference is small, its efficiency is only about 2–3 %.\n"
  "• OTEC needs ΔT ≥ about 20 °C (tropical seas)\n• Low ΔT → very low efficiency (2–3 %)")

Q("Ocean wave energy is derived mainly from",
  "the wind blowing over the sea surface", "the gravitational pull of the moon",
  "the heat inside the earth", "the rotation of the earth alone",
  "Waves are raised by the ==wind blowing over the ocean==, so wave energy is an indirect form of solar energy.\n"
  "Tides, on the other hand, are caused by the moon and the sun's gravity.\n"
  "• Waves → wind → sun (indirect solar)\n• Tides → gravity of moon and sun")

Q("Biogas is produced from cattle dung and organic wastes by",
  "anaerobic digestion (in the absence of air)", "complete combustion in air",
  "photosynthesis", "electrolysis",
  "Bacteria break down the organic matter ==in the absence of oxygen (anaerobic digestion)== to give biogas (about 55–65 % methane and 30–40 % CO_{2}).\n"
  "• Digested slurry is a good manure")

Q("Small hydro, rooftop solar and small wind units are called 'distributed generation' because",
  "they are installed in small units close to where the energy is used", "they distribute the load equally among phases",
  "they are always connected to the national grid at 400 kV", "they work only at night",
  "Distributed generation means ==small generating units located near the loads== (homes, villages, industries), which reduces transmission losses and improves reliability.\n"
  "• Many such units with storage and control form a microgrid")

Q("On the day of an equinox, the length of the day (sunrise to sunset) at any place on earth is about",
  "12 hours", "24 hours", "8 hours", "it depends only on the longitude",
  "At an equinox the declination is zero, so the sunset hour angle is 90° everywhere and the day length = 2 × 90°/15° = ==12 hours==.\n"
  "• Day length = (2/15) cos^{−1}(−tan φ tan δ) hours\n• δ = 0 → 12 hours at all latitudes")


# ============================================================ Chapter 2
chapter(2, "Solar Photovoltaic Cells & Microhydel Power",
        "the solar PV cell and its operating principle, I–V and P–V characteristics, fill factor, efficiency, modules, arrays and PV systems, and microhydel plants with their operating principle, components and turbines")

Q("The I–V curves A and B of the same PV module at the same cell temperature are shown. Compared with curve A, curve B was obtained at",
  "about half the irradiance", "about double the irradiance", "a much higher cell temperature", "the same irradiance with more series cells",
  "The short-circuit current is proportional to irradiance: it has fallen from 9 A to 4.5 A, so the irradiance is ==about half==.\n"
  "The open-circuit voltage falls only a little (38 V → 36.5 V), because V_{oc} varies with the logarithm of irradiance.\n"
  "• I_{sc} ∝ irradiance\n• V_{oc} ∝ ln(irradiance) — changes only slightly", fig="c2_iv")

Q("The P–V curve of a PV module is shown. The current of the module at its maximum power point is",
  "4 A", "72 A", "1296 A", "0.25 A",
  "At the MPP: P_{m} = 72 W and V_{m} = 18 V.\n"
  "I_{m} = P_{m}/V_{m} = 72/18 = ==4 A==.\n"
  "• At the MPP, dP/dV = 0\n• P = V × I at every point of the curve", fig="c2_pv")

Q("Each module in the string shown gives 30 V at its maximum power point. Module M2 is fully shaded, so its diode D2 conducts. The string voltage is now about",
  "60 V (less one diode drop)", "90 V", "30 V", "zero",
  "D2 is a bypass diode: it carries the string current around the shaded module M2, so only M1 and M3 contribute.\n"
  "String voltage ≈ 30 + 30 − 0.7 ≈ ==60 V (less one diode drop)==. The string keeps working instead of stopping completely.\n"
  "• Bypass diode → across each module (parallel)\n• Blocking diode → in series with the string", fig="c2_byp")

Q("A hilly site offers a very high head (about 300 m) with a small water flow. Using the chart shown, the most suitable turbine is the",
  "Pelton wheel", "Kaplan turbine", "propeller turbine", "Francis turbine",
  "High head with small flow lies in the upper-left region of the chart → ==Pelton wheel== (impulse turbine).\n"
  "• High head, small flow → Pelton (impulse)\n• Medium head → Francis (reaction)\n• Low head, large flow → Kaplan (reaction, axial flow)", fig="c2_turb")

Q("A solar PV cell is basically a",
  "large-area p–n junction diode", "bipolar junction transistor", "thermocouple", "parallel-plate capacitor",
  "A solar cell is a ==large-area p–n junction diode==. Light creates electron–hole pairs and the junction field separates them to give a current.\n"
  "• Dark cell behaves like an ordinary diode")

Q("The energy of a photon of wavelength 0.62 μm is about",
  "2 eV", "0.62 eV", "1.24 eV", "0.5 eV",
  "E (eV) = 1.24/λ (μm) = 1.24/0.62 = ==2 eV==.\n"
  "• E = hc/λ = 1.24/λ(μm) eV\n• Shorter wavelength → higher photon energy")

Q("In a silicon solar cell, the photon energy in excess of the band gap is",
  "lost as heat in the cell", "converted into a second electron–hole pair", "reflected back to the sun", "stored in the junction capacitance",
  "One photon can create only one electron–hole pair. Any energy above E_{g} is ==given up as heat (thermalisation)==. This, together with photons below E_{g}, limits the cell efficiency.\n"
  "• Photon energy < E_{g} → not absorbed\n• Photon energy > E_{g} → excess lost as heat")

Q("For the highest efficiency of a single-junction solar cell under sunlight, the semiconductor band gap should be about",
  "1.4 eV", "0.3 eV", "3.4 eV", "6 eV",
  "A band gap of ==about 1.1–1.5 eV (best near 1.4 eV)== balances the photons that are absorbed against the voltage obtained. GaAs (1.42 eV) and CdTe (1.45 eV) are close to this value.\n"
  "• Too small E_{g} → low voltage\n• Too large E_{g} → few photons absorbed")

Q("The open-circuit voltage of a solar cell varies with the incident irradiance",
  "logarithmically (only slightly)", "linearly", "as the square of irradiance", "inversely",
  "V_{oc} = (kT/q) ln(I_{L}/I_{0} + 1), so it changes ==logarithmically, i.e. only slightly==, with irradiance, while I_{sc} changes in direct proportion.\n"
  "• V_{oc} ∝ ln(irradiance)\n• I_{sc} ∝ irradiance")

Q("In the equivalent circuit of a solar cell, the current source represents",
  "the light-generated (photo) current", "the dark saturation current of the diode",
  "the leakage current through the shunt resistance", "the current lost in the series resistance",
  "The current source gives the ==photo-generated current I_{L}==, which is proportional to irradiance. The diode, series resistance R_{s} and shunt resistance R_{sh} model the losses.\n"
  "• I = I_{L} − I_{D} − I_{sh}")

Q("A solar cell has V_{oc} = 0.6 V and I_{sc} = 5 A. Its maximum power is 2.4 W. The fill factor is",
  "0.8", "0.75", "0.48", "1.25",
  "FF = P_{max}/(V_{oc} I_{sc}) = 2.4/(0.6 × 5) = 2.4/3 = ==0.8==.\n"
  "• Good crystalline cells: FF ≈ 0.7–0.85\n• Higher FF → squarer I–V curve")

Q("A solar cell of area 100 cm^{2} gives 1.8 W under an irradiance of 1000 W/m^{2}. Its efficiency is",
  "18 %", "1.8 %", "10 %", "15 %",
  "Input power = 1000 W/m^{2} × 0.01 m^{2} = 10 W.\n"
  "η = 1.8/10 = ==18 %==.\n"
  "• 100 cm^{2} = 0.01 m^{2}\n• η = P_{max}/(irradiance × area)")

Q("A PV array must supply a 120 V DC bus using modules of 24 V nominal rating. The number of modules to be connected in series in each string is",
  "5", "24", "4", "120",
  "Modules in series = bus voltage/module voltage = 120/24 = ==5==.\n"
  "• Series → adds voltage\n• Parallel strings → add current")

Q("A 300 W crystalline silicon module has a power temperature coefficient of −0.4 % per °C. At a cell temperature of 50 °C (STC is 25 °C), its maximum power is about",
  "270 W", "300 W", "240 W", "330 W",
  "Rise = 50 − 25 = 25 °C. Fall = 0.4 % × 25 = 10 %.\n"
  "P = 300 × 0.9 = ==270 W==.\n"
  "• PV output falls as the cell heats up\n• Mainly because V_{oc} falls with temperature")

Q("The Nominal Operating Cell Temperature (NOCT) of a PV module is measured at",
  "800 W/m^{2} irradiance, 20 °C ambient temperature and 1 m/s wind speed", "1000 W/m^{2} irradiance and 25 °C cell temperature",
  "1367 W/m^{2} and AM 0", "500 W/m^{2} irradiance and 0 °C",
  "NOCT is the cell temperature of an open-circuited module at ==800 W/m^{2}, 20 °C ambient and 1 m/s wind==. It is typically 42–48 °C and gives a realistic field temperature.\n"
  "• STC: 1000 W/m^{2}, 25 °C cell, AM 1.5")

Q("In thin-film solar cells, the abbreviation CIGS stands for",
  "copper indium gallium selenide", "cadmium indium germanium sulphide",
  "crystalline indium gallium silicon", "copper iron gallium silicide",
  "CIGS = ==copper indium gallium (di)selenide==, a thin-film absorber with good efficiency.\n"
  "• Other thin films: amorphous silicon (a-Si), cadmium telluride (CdTe)")

Q("An anti-reflection coating is applied on the top surface of a solar cell to",
  "reduce the light reflected from the surface so that more light enters the cell", "protect the cell from rain only",
  "increase the band gap of silicon", "reduce the cell temperature at night",
  "Bare silicon reflects over 30 % of sunlight. A thin coating (e.g. silicon nitride), along with surface texturing, ==reduces reflection so more light is absorbed==, raising the current. It also gives cells their dark-blue colour.\n"
  "• Anti-reflection coating + surface texturing → more light trapped\n• Common coating: silicon nitride")

Q("When a PV array is partially shaded and its modules have bypass diodes, its P–V characteristic shows",
  "more than one peak (local maxima)", "a single sharp peak at V_{oc}", "a straight line", "zero power at all voltages",
  "Shaded parts are bypassed at different voltages, so the P–V curve gets ==several peaks (local maxima)==. A simple MPPT may lock on to a local peak instead of the global maximum.\n"
  "• Partial shading → several local peaks on the P–V curve\n• Global-search MPPT is needed to find the true maximum")

Q("In a stand-alone PV system, the main job of the charge controller is to",
  "protect the battery from over-charging and from deep discharge", "convert DC to AC",
  "track the position of the sun", "step up the AC voltage for the grid",
  "The charge controller ==stops charging when the battery is full and disconnects the load when the battery is deeply discharged==, which protects the battery and extends its life. Many charge controllers also include MPPT.\n"
  "• Charge controller → over-charge and deep-discharge protection\n• Types: PWM and MPPT charge controllers")

Q("The 'anti-islanding' protection in a grid-connected solar inverter",
  "stops the inverter from feeding power when the grid supply fails", "prevents lightning strikes on the array",
  "keeps the inverter running during a grid failure", "isolates the battery from the panels at night",
  "If the grid fails, the inverter must ==disconnect and stop feeding power== so that a local section is not left live ('island'). This protects line workers and equipment.\n"
  "• Islanding → part of the network stays live from local generation after the grid fails\n• Anti-islanding → inverter trips within a few seconds")

Q("A rural home uses five 10 W LED lamps for 6 hours a day. With 5 peak sun hours per day and neglecting all losses, the PV array rating needed is",
  "60 W", "300 W", "50 W", "30 W",
  "Daily energy = 5 × 10 W × 6 h = 300 Wh.\n"
  "Array rating = 300 Wh/5 h = ==60 W==.\n"
  "• PV rating = daily energy/peak sun hours\n• In practice, increase it for losses (about 25–30 %)")

Q("As per the Indian classification of small hydro, a mini hydel plant has a capacity of",
  "101 kW to 2 MW", "up to 100 kW", "2 MW to 25 MW", "above 25 MW",
  "Micro: up to 100 kW · ==Mini: 101 kW to 2 MW== · Small: 2 MW to 25 MW.\n"
  "• Plants up to 25 MW are treated as renewable (small hydro) in India")

Q("A microhydel plant works by converting",
  "the potential energy of water at a height into electrical energy through a turbine and generator",
  "the heat of water into electricity", "the chemical energy of water into electricity", "the kinetic energy of wind into electricity",
  "Water stored at a height has ==potential energy==. In the penstock it becomes kinetic energy, the turbine changes it into mechanical energy and the generator into electrical energy.\n"
  "• P = ρ g Q H η")

Q("A microhydel plant has a net head of 20 m and a flow of 0.05 m^{3}/s. Taking g = 10 m/s^{2}, ρ = 1000 kg/m^{3} and an overall efficiency of 80 %, the electrical output is",
  "8 kW", "10 kW", "800 W", "80 kW",
  "P = ρ g Q H η = 1000 × 10 × 0.05 × 20 × 0.8 = ==8000 W = 8 kW==.\n"
  "• Hydraulic power = ρ g Q H\n• Electrical output = hydraulic power × overall efficiency")

Q("Water flows at 0.1 m^{3}/s through a net head of 10 m. Taking g = 9.81 m/s^{2}, the hydraulic power available is",
  "9.81 kW", "1 kW", "98.1 kW", "0.981 kW",
  "P = ρ g Q H = 1000 × 9.81 × 0.1 × 10 = ==9810 W ≈ 9.81 kW==.\n"
  "• Quick rule: P (kW) ≈ 9.81 × Q (m^{3}/s) × H (m)")

Q("A microhydel site has a gross head of 50 m. The friction loss in the penstock at full flow is 5 m. The net head available at the turbine is",
  "45 m", "55 m", "50 m", "10 m",
  "Net head = gross head − head losses = 50 − 5 = ==45 m==.\n"
  "Power is calculated with the net head: P = ρ g Q H_{net} η.\n"
  "• Gross head → level difference between forebay and turbine\n• Penstock losses are usually kept below about 10 %")

Q("The Pelton wheel used for high-head microhydel sites is",
  "an impulse turbine", "a reaction turbine", "an axial-flow propeller turbine", "a mixed-flow reaction turbine",
  "In a Pelton wheel, all the head is changed into a high-speed jet from a nozzle, which strikes the buckets → ==impulse turbine==.\n"
  "• Impulse: Pelton, Turgo, cross-flow\n• Reaction: Francis, Kaplan, propeller")

Q("In a microhydel scheme, the tail race is the channel that",
  "carries the water from the turbine back to the river", "brings water from the intake to the forebay",
  "stores water for the dry season", "houses the generator and the controller",
  "After passing through the turbine, the water is returned to the river through the ==tail race==.\n"
  "• Intake → channel → forebay → penstock → turbine → tail race")

Q("In a microhydel scheme, the forebay is",
  "a small tank at the head of the penstock that settles silt and gives a steady water level", "the pipe that carries water to the turbine",
  "the channel that takes water back to the river after the turbine", "the room that houses the generator",
  "The ==forebay is a small pond at the top of the penstock==. It lets silt settle and keeps a steady water level so that air does not enter the penstock.\n"
  "• Channel → forebay → penstock → turbine → tail race")

Q("A trash rack is provided at the intake of a microhydel scheme to",
  "stop floating debris, leaves and stones from entering the channel and penstock", "measure the water flow",
  "control the turbine speed", "reduce the water hammer pressure",
  "The trash rack is a ==grid of steel bars that stops debris from reaching the penstock and turbine==. It must be cleaned regularly so that the head loss stays small.\n"
  "• Trash rack → at the intake, stops debris\n• Desilting tank/forebay → settles sand and silt")


# ============================================================ Chapter 3
chapter(3, "Wind Energy: Wind Patterns, Wind Data, Site Selection & Wind Generators",
        "the origin and patterns of wind, wind data and its analysis, power in the wind, Betz limit, tip-speed ratio, site selection, types of wind turbines and wind electric generators, control and grid integration")

Q("The wind rose of a proposed wind-farm site is shown. The turbines should be laid out mainly to face the prevailing wind, which blows from the",
  "south-west", "north", "east", "north-east",
  "In a wind rose, the longest arm shows the direction from which the wind blows most often (and with most energy). Here the longest arm is ==south-west==, as in the south-west monsoon over Tamil Nadu.\n"
  "• Wind rose → frequency (and energy) of wind by direction\n• Turbines are spaced more along the prevailing wind direction", fig="c3_rose")

Q("The C_{p}–λ curve of a wind turbine with a rotor radius of 35 m is shown. To get the maximum power coefficient in a 10 m/s wind, the rotor must turn at an angular speed of",
  "2 rad/s", "7 rad/s", "0.5 rad/s", "24.5 rad/s",
  "C_{p} is maximum (0.45) at λ = 7.\n"
  "λ = ωR/V → ω = λV/R = 7 × 10/35 = ==2 rad/s== (about 19 rpm).\n"
  "• Tip-speed ratio λ = ωR/V\n• Variable-speed turbines change ω with V to keep λ at its best value", fig="c3_cp")

Q("In the horizontal-axis wind turbine shown, the part marked X that houses the gearbox, generator and brake at the top of the tower is the",
  "nacelle", "hub", "yaw bearing", "foundation",
  "X is the ==nacelle==, the housing on top of the tower that contains the main shaft, gearbox, generator, brake and controls.\n"
  "Y is the hub (holds the blades) and Z is the tower.\n"
  "• The nacelle turns on the yaw bearing to face the wind", fig="c3_hawt")

Q("The power curve of a 2 MW wind turbine is shown. When the wind speed is 30 m/s, its output is",
  "zero", "2 MW", "more than 2 MW", "about 1 MW",
  "Above the cut-out speed (25 m/s) the turbine is braked and feathered for safety, so at 30 m/s the output is ==zero==.\n"
  "• Below 3 m/s (cut-in) → no output\n• 12–25 m/s → rated output (2 MW)\n• Above 25 m/s → shut down", fig="c3_curve")

Q("The large-scale (global) circulation of winds over the earth is mainly due to",
  "uneven solar heating of the equator and the poles, together with the earth's rotation", "the pull of the moon",
  "the heat from inside the earth", "the ocean tides",
  "Air near the equator is heated more than at the poles, so it rises and cooler air flows in. ==Uneven solar heating, combined with the earth's rotation (Coriolis effect)==, sets up the global wind belts.\n"
  "• Wind = air moving from high pressure to low pressure\n• Cause: uneven heating by the sun + earth's rotation")

Q("The Coriolis force, which deflects the moving air to the right in the northern hemisphere, is caused by",
  "the rotation of the earth", "the uneven heating of land and sea", "surface friction", "the earth's magnetic field",
  "The ==earth's rotation== makes moving air appear to turn: to the right in the northern hemisphere and to the left in the southern hemisphere.\n"
  "• Coriolis effect → due to earth's rotation\n• Northern hemisphere → deflects to the right")

Q("In hilly areas, during a sunny day the local wind (valley breeze) blows",
  "up the slope, from the valley towards the hill top", "down the slope, from the hill top into the valley",
  "only from the sea to the land", "only at night",
  "In the day the slopes heat up quickly, warm air rises and wind flows ==up the valley towards the hill top== (valley breeze). At night cold air drains down (mountain breeze).\n"
  "• Day → valley breeze (up-slope), sea breeze (sea to land)\n• Night → mountain breeze (down-slope), land breeze (land to sea)")

Q("The Weibull distribution used to describe wind-speed data has two parameters, which are",
  "the shape factor k and the scale factor c", "the mean and the median", "the air density and the hub height", "the cut-in and cut-out speeds",
  "The Weibull probability density is f(v) = (k/c)(v/c)^{k−1} e^{−(v/c)^{k}}, with ==shape factor k and scale factor c (m/s)==.\n"
  "• k = 2 → Rayleigh distribution\n• Larger k → steadier wind")

Q("For a wind speed of 5 m/s and an air density of 1.2 kg/m^{3}, the power density in the wind is",
  "75 W/m^{2}", "15 W/m^{2}", "150 W/m^{2}", "30 W/m^{2}",
  "P/A = ½ ρ V^{3} = 0.5 × 1.2 × 5^{3} = 0.6 × 125 = ==75 W/m^{2}==.\n"
  "• Power density = ½ ρ V^{3}")

Q("If the wind speed at a site rises from 6 m/s to 9 m/s, the power available in the wind becomes",
  "3.375 times", "1.5 times", "2.25 times", "4.5 times",
  "P ∝ V^{3} → (9/6)^{3} = (1.5)^{3} = ==3.375 times==.\n"
  "• Small rise in wind speed → large rise in power")

Q("A wind turbine has a swept area of 50 m^{2} and a power coefficient of 0.5. For a wind speed of 10 m/s and air density 1.2 kg/m^{3}, its power output is",
  "15 kW", "30 kW", "60 kW", "7.5 kW",
  "P = ½ ρ A V^{3} C_{p} = 0.5 × 1.2 × 50 × 1000 × 0.5 = ==15 000 W = 15 kW==.\n"
  "• Power in the wind = ½ ρ A V^{3}\n• Power extracted = C_{p} × power in the wind")

Q("At a hill-top site the air density is 10 % lower than at sea level. For the same wind speed, the power available in the wind is",
  "10 % lower", "unchanged", "30 % lower", "10 % higher",
  "P = ½ ρ A V^{3} is directly proportional to air density ρ → ==10 % lower==.\n"
  "• P ∝ ρ (linear), P ∝ A, P ∝ V^{3}")

Q("According to the Betz theory, for maximum power extraction the wind speed at the plane of the rotor is",
  "two-thirds of the upstream wind speed", "one-third of the upstream wind speed", "equal to the upstream wind speed", "zero",
  "At the Betz optimum the far-downstream speed is V/3 and the speed at the rotor is the average: (V + V/3)/2 = ==2V/3==.\n"
  "• Axial induction factor a = 1/3\n• C_{p,max} = 16/27 ≈ 0.593")

Q("A three-bladed rotor of radius 10 m has blades of average width 1 m. Its solidity is about",
  "9.5 %", "30 %", "3 %", "95 %",
  "Solidity = blade area/swept area = (3 × 1 × 10)/(π × 10^{2}) = 30/314 ≈ ==9.5 %==.\n"
  "• Low solidity → high tip-speed ratio, low starting torque (electricity generation)\n• High solidity → high starting torque (water pumping)")

Q("The Savonius rotor (an S-shaped vertical-axis rotor) works mainly on",
  "the drag force of the wind", "the lift force on aerofoil blades", "the buoyancy of air", "the Coriolis force",
  "The Savonius rotor is a ==drag-type== machine: the wind pushes harder on the concave cup than on the convex one. It is self-starting with high torque but low speed and low efficiency.\n"
  "• Savonius → drag type, self-starting, low efficiency\n• Darrieus → lift type, efficient, not self-starting")

Q("A major drawback of the Darrieus (egg-beater) vertical-axis wind turbine is that it",
  "is not self-starting", "needs a yaw mechanism", "works only on drag", "must have its generator on top of the tower",
  "The Darrieus rotor uses lift on curved aerofoil blades and is efficient, but it is ==not self-starting== and needs a motor or a small Savonius rotor to start it.\n"
  "• It accepts wind from any direction (no yaw needed)")

Q("A smooth, rounded hill is a good site for a wind turbine because",
  "the wind speeds up as it flows over the crest of the hill", "the air density is higher on hill tops",
  "there is no turbulence anywhere on hills", "the wind direction never changes on hills",
  "The hill squeezes the flow, so the ==wind accelerates over the rounded crest== (speed-up effect). Steep, rough cliffs should be avoided, as they cause turbulence.\n"
  "• Good site: high mean wind speed, smooth rounded hills, open plains or coast\n• Avoid obstacles and turbulent steep cliffs")

Q("The term 'wind shear' refers to",
  "the increase of wind speed with height above the ground", "the sudden change of wind direction",
  "the breaking of turbine blades in storms", "the shadow cast by the rotating blades",
  "Near the ground, surface friction slows the wind, so ==wind speed increases with height==. This change with height is called wind shear; that is why tall towers are used.\n"
  "• V_{2}/V_{1} = (h_{2}/h_{1})^{α}")

Q("The wind speed at 10 m height is 4 m/s. Using the power law with exponent α = 1/3 (rough terrain), the wind speed at 80 m height is",
  "8 m/s", "32 m/s", "6 m/s", "12 m/s",
  "V_{2} = V_{1}(h_{2}/h_{1})^{α} = 4 × (80/10)^{1/3} = 4 × 8^{1/3} = 4 × 2 = ==8 m/s==.\n"
  "• Rough terrain → larger α (stronger wind shear)")

Q("A synchronous generator directly connected to the grid is rarely used in a wind turbine because",
  "it must run at a fixed speed, so gusts cause large torque shocks and hunting", "it cannot generate active power",
  "it always draws reactive power from the grid", "it cannot be built for more than 10 kW",
  "A grid-locked synchronous generator ==must run at exactly synchronous speed==; the fluctuating wind torque then causes heavy shocks on the drive train and oscillations (hunting). Induction generators (with slip) or synchronous generators with full converters are used instead.\n"
  "• Fixed-speed SG → torque shocks and hunting\n• Wind turbines use SCIG, DFIG or SG/PMSG with a full converter")

Q("A wound-rotor induction generator with electronically controlled external rotor resistance (as in 'OptiSlip') allows",
  "a limited speed variation of about 10 % above synchronous speed", "operation at any speed from zero to twice synchronous",
  "operation without a gearbox", "the generator to supply reactive power to the grid",
  "Changing the rotor resistance changes the slip, giving ==a limited speed range (about 10 %) above synchronous speed==. The slip power is wasted as heat in the resistors.\n"
  "• OptiSlip → about 10 % speed range, slip power lost as heat\n• DFIG → wider range, slip power fed back to the grid")

Q("A 4-pole, 50 Hz induction generator in a wind turbine runs at a slip of −2 %. Its rotor speed is",
  "1530 rpm", "1470 rpm", "1500 rpm", "1560 rpm",
  "N_{s} = 120f/P = 1500 rpm. As a generator it runs above N_{s}: N = N_{s}(1 − s) = 1500 × 1.02 = ==1530 rpm==.\n"
  "• Induction generator → negative slip (speed above synchronous)")

Q("A wind turbine rotor turns at 20 rpm and drives a generator at 1500 rpm. The gearbox ratio is",
  "1 : 75", "1 : 20", "1 : 150", "1 : 7.5",
  "Gear ratio = 1500/20 = 75 → ==1 : 75== (speed step-up).\n"
  "• Large rotors turn slowly, so a step-up gearbox (or a multipole generator) is needed")

Q("In small wind turbines, 'furling' is a method of",
  "turning the rotor out of the wind by a hinged tail vane in high winds", "changing the blade pitch with a motor",
  "braking the rotor with a disc brake every night", "raising the tower height",
  "In furling, the tail vane is hinged so that in strong winds ==the rotor swings out of the wind direction==, reducing the power and protecting the machine.\n"
  "• Large turbines use pitch or stall control instead")

Q("A 1 MW wind turbine produces 2190 MWh in a year. Its annual capacity factor is",
  "25 %", "21.9 %", "50 %", "2.5 %",
  "Maximum possible energy = 1 MW × 8760 h = 8760 MWh.\n"
  "CF = 2190/8760 = ==0.25 = 25 %==.\n"
  "• Capacity factor = actual energy/(rated power × 8760 h)")

Q("The wind vane at a wind monitoring station is used to measure the",
  "wind direction", "wind speed", "air temperature", "air pressure",
  "The wind vane points into the wind and gives the ==wind direction==. Wind speed is measured by the cup anemometer.\n"
  "• Both are mounted on a met (meteorological) mast at several heights")

Q("A wind turbine of rotor radius 30 m turns at 2 rad/s. The linear speed of the blade tip is",
  "60 m/s", "15 m/s", "30 m/s", "120 m/s",
  "Tip speed = ωR = 2 × 30 = ==60 m/s==.\n"
  "• Tip speed = ω R = 2πNR/60\n• Tip speed ratio = tip speed/wind speed")

Q("Offshore wind farms are attractive mainly because",
  "winds over the sea are stronger and steadier with less turbulence", "they are cheaper to install than onshore farms",
  "they need no power cables", "sea water cools the blades",
  "Over the smooth sea surface, ==winds are stronger and steadier with low turbulence==, and large turbines can be used. However, installation and maintenance are costly.\n"
  "• Offshore → stronger, steadier winds, low turbulence, little land use\n• Drawback → high installation and maintenance cost")

Q("The 'low-voltage ride-through' (LVRT) requirement of the grid code means that a wind turbine must",
  "stay connected and support the grid during a short voltage dip", "disconnect immediately at any voltage dip",
  "operate only at low voltage", "run without any protection",
  "With LVRT, the wind turbine must ==remain connected during short grid faults (voltage dips)== and help restore the voltage, instead of tripping and making the disturbance worse.\n"
  "• LVRT → stay connected during voltage dips\n• Helps grid stability when wind penetration is high")

Q("The rated wind speed of most large wind turbines, at which they first reach their full rated power, lies in the range",
  "11 to 15 m/s", "2 to 4 m/s", "25 to 30 m/s", "40 to 50 m/s",
  "Typical values: cut-in 3–4 m/s, ==rated 11–15 m/s==, cut-out about 25 m/s.\n"
  "• Between rated and cut-out speed, pitch or stall control keeps the power constant")


# ============================================================ Chapter 4
chapter(4, "Fuel Cells, Batteries & Supercapacitors",
        "fuel cell principle, types, reactions, losses and stacks; lead-acid, nickel and lithium-ion batteries, their ratings, charging and life; supercapacitors and other energy-storage devices")

Q("In the proton exchange membrane (PEM) fuel cell shown, the particle X that passes through the membrane from the anode to the cathode is the",
  "hydrogen ion (proton, H^{+})", "electron", "oxide ion (O^{2−})", "water molecule",
  "At the anode H_{2} → 2H^{+} + 2e^{−}. The ==protons (H^{+})== cross the membrane, while the electrons go round the external circuit through the load. At the cathode they combine with oxygen to form water.\n"
  "• PEMFC/PAFC → H^{+} moves\n• SOFC → O^{2−} moves\n• MCFC → CO_{3}^{2−} moves", fig="c4_fc")

Q("Six 12 V, 100 Ah batteries are connected as shown (three in series in each string, two strings in parallel). The voltage, ampere-hour capacity and stored energy of the bank are",
  "36 V, 200 Ah, 7.2 kWh", "72 V, 100 Ah, 7.2 kWh", "36 V, 600 Ah, 21.6 kWh", "12 V, 600 Ah, 7.2 kWh",
  "Series: 3 × 12 = 36 V. Parallel: 2 × 100 = 200 Ah.\n"
  "Energy = 36 × 200 = 7200 Wh = 7.2 kWh → ==36 V, 200 Ah, 7.2 kWh==.\n"
  "• Series → voltage adds, Ah unchanged\n• Parallel → Ah adds, voltage unchanged\n• Energy = total of all batteries (6 × 1.2 kWh)", fig="c4_bank")

Q("A lead-acid cell is discharged at a constant current of 5 A, as shown, until it reaches the cut-off voltage. Its capacity at this discharge rate is",
  "100 Ah", "20 Ah", "5 Ah", "175 Ah",
  "The cell reaches 1.75 V after 20 h.\n"
  "Capacity = current × time = 5 A × 20 h = ==100 Ah== (the C/20 or 20-hour rating).\n"
  "• Capacity (Ah) = I × t up to the cut-off voltage", fig="c4_dis")

Q("In the electric double-layer capacitor shown, a double layer forms at each electrode. If each double layer has a capacitance C, the capacitance of the whole cell is",
  "C/2", "C", "2C", "C^{2}",
  "The two double layers (one at each electrode) are in ==series==, so the cell capacitance = C × C/(C + C) = ==C/2==.\n"
  "• Huge electrode area (porous carbon) and a tiny charge separation (nm) give capacitances of thousands of farads", fig="c4_sc")

Q("The reaction at the anode of a hydrogen–oxygen (PEM) fuel cell is",
  "H_{2} → 2H^{+} + 2e^{−}", "½O_{2} + 2H^{+} + 2e^{−} → H_{2}O", "2H_{2}O → 2H_{2} + O_{2}", "H_{2} + ½O_{2} → H_{2}O + heat",
  "At the anode, hydrogen is split (oxidised) into protons and electrons: ==H_{2} → 2H^{+} + 2e^{−}==.\n"
  "At the cathode: ½O_{2} + 2H^{+} + 2e^{−} → H_{2}O.\n"
  "• Anode → oxidation (fuel side)\n• Cathode → reduction (oxygen side)")

Q("In a solid oxide fuel cell (SOFC), the ion that moves through the electrolyte is the",
  "oxide ion (O^{2−})", "hydrogen ion (H^{+})", "carbonate ion (CO_{3}^{2−})", "hydroxyl ion (OH^{−})",
  "In an SOFC, oxygen is reduced at the cathode and the ==oxide ions (O^{2−})== travel through the hot ceramic electrolyte to the anode.\n"
  "• SOFC → O^{2−}\n• AFC → OH^{−}\n• MCFC → CO_{3}^{2−}")

Q("In a molten carbonate fuel cell (MCFC), the charge is carried through the electrolyte by",
  "carbonate ions (CO_{3}^{2−})", "protons (H^{+})", "oxide ions (O^{2−})", "electrons",
  "The MCFC uses a molten mixture of lithium and potassium carbonates at about 650 °C; ==carbonate ions (CO_{3}^{2−})== move from the cathode to the anode. CO_{2} must therefore be supplied at the cathode.\n"
  "• MCFC → about 650 °C, carbonate electrolyte\n• CO_{2} recycled from anode exhaust to cathode")

Q("A fuel-cell stack must give 48 V, and each cell operates at 0.6 V on load. The number of cells to be connected in series is",
  "80", "48", "29", "60",
  "Number of cells = 48/0.6 = ==80==.\n"
  "• A single cell gives only about 0.6–0.8 V on load\n• Cells are stacked in series for voltage")

Q("A fuel-cell stack of 50 cells in series, each at 0.7 V, delivers a current of 100 A. Its output power is",
  "3.5 kW", "35 kW", "70 W", "5 kW",
  "Stack voltage = 50 × 0.7 = 35 V. Power = 35 × 100 = 3500 W = ==3.5 kW==.\n"
  "• Stack voltage = number of cells × cell voltage\n• Power = stack voltage × current")

Q("On the polarisation curve of a fuel cell, the sharp voltage drop at very LOW current densities is caused mainly by",
  "activation losses (slow electrode reactions)", "concentration (mass transport) losses",
  "the ohmic resistance of the membrane only", "fuel crossover alone at high current",
  "At low current densities, energy is needed to start the electrochemical reactions at the electrodes → ==activation losses==.\n"
  "• Low current → activation loss\n• Middle → ohmic loss (linear region)\n• High current → concentration loss")

Q("A reformer is used in a fuel-cell power plant to",
  "produce hydrogen-rich gas from fuels such as natural gas or methanol", "convert DC into AC",
  "cool the fuel cell stack", "store the electricity produced",
  "Pure hydrogen is not easily available, so a ==reformer extracts hydrogen from hydrocarbon fuels (natural gas, methanol, biogas)== using steam.\n"
  "• High-temperature cells (MCFC, SOFC) can reform fuel internally")

Q("The direct methanol fuel cell (DMFC) is fed with",
  "liquid methanol directly at the anode, without reforming", "pure hydrogen gas only", "methane at 800 °C", "coal gas",
  "The DMFC uses ==methanol (mixed with water) fed directly to the anode==. Being a liquid, methanol is easy to store, making DMFCs suitable for small portable equipment.\n"
  "• DMFC → methanol fed directly, no reformer\n• Used for portable and small power units")

Q("The catalyst used on the electrodes of a low-temperature PEM fuel cell is generally",
  "platinum", "iron", "copper", "lead",
  "Low-temperature cells need a costly ==platinum== catalyst to speed up the reactions. This platinum is easily poisoned by carbon monoxide, so very pure hydrogen is needed.\n"
  "• High-temperature cells (SOFC, MCFC) can use nickel")

Q("Fuel cells supplying AC loads or the grid need a power-conditioning unit containing an inverter because",
  "a fuel cell gives a low-voltage DC output", "a fuel cell gives a high-frequency AC output",
  "a fuel cell gives 3-phase AC at 50 Hz", "the fuel cell output is zero at full load",
  "A fuel cell produces ==low-voltage DC== that falls with load. A DC–DC converter steps it up and regulates it, and an inverter converts it to AC.\n"
  "• Fuel cell → low-voltage DC output\n• Power conditioning: DC–DC converter + inverter")

Q("The main difference between a fuel cell and a battery is that a fuel cell",
  "keeps producing electricity as long as fuel and oxidant are supplied from outside", "stores its reactants inside a sealed case",
  "must be recharged from the mains like a battery", "produces AC directly",
  "A battery stores a fixed amount of reactants inside it, while a fuel cell ==works continuously as long as fuel and oxygen are fed from outside==. It does not run down or need recharging.\n"
  "• Fuel cell → energy converter (fuel supplied from outside)\n• Battery → energy store (reactants inside)")

Q("When a lead-acid cell is discharged,",
  "both plates change to lead sulphate and the specific gravity of the acid falls", "both plates change to lead peroxide and the specific gravity rises",
  "the positive plate becomes spongy lead", "the electrolyte becomes pure water at once",
  "On discharge, PbO_{2} (positive) and Pb (negative) both change into ==PbSO_{4}==, using up sulphuric acid and making water, so ==the specific gravity falls== (about 1.28 → 1.12).\n"
  "• Specific gravity shows the state of charge")

Q("The nominal voltage of a nickel–cadmium (Ni–Cd) cell is",
  "1.2 V", "2.0 V", "3.6 V", "0.6 V",
  "Ni–Cd and Ni–MH cells have a nominal voltage of ==1.2 V==.\n"
  "• Lead-acid → 2 V\n• Li-ion → 3.6–3.7 V\n• LiFePO_{4} → 3.2 V")

Q("A 200 Ah battery is discharged at a constant current of 40 A. Ignoring the change of capacity with rate, it will last for",
  "5 hours", "8 hours", "0.2 hours", "240 hours",
  "Time = capacity/current = 200/40 = ==5 h== (a C/5 discharge rate).\n"
  "• t = Ah/I")

Q("The energy stored in a fully charged 12 V, 200 Ah battery is",
  "2.4 kWh", "200 Wh", "24 kWh", "16.7 kWh",
  "Energy = V × Ah = 12 × 200 = 2400 Wh = ==2.4 kWh==.\n"
  "• Wh = V × Ah")

Q("A 150 Ah battery has delivered 90 Ah since it was fully charged. Its depth of discharge (DoD) and state of charge (SoC) are",
  "60 % and 40 %", "40 % and 60 %", "90 % and 10 %", "60 % and 60 %",
  "DoD = 90/150 = 60 %. SoC = 100 − 60 = 40 % → ==60 % and 40 %==.\n"
  "• SoC + DoD = 100 %\n• Smaller DoD per cycle → longer battery life")

Q("'Sulphation' that permanently reduces the capacity of a lead-acid battery is caused mainly by",
  "leaving the battery in a discharged condition for a long time", "charging it at the correct float voltage",
  "keeping the electrolyte level correct", "using distilled water for topping up",
  "If a lead-acid battery is ==left discharged (or under-charged) for long==, the fine lead sulphate turns into hard crystals that do not convert back on charging — this is sulphation.\n"
  "• Sulphation → hard PbSO_{4} crystals\n• Prevent it by keeping the battery fully charged")

Q("Lithium iron phosphate (LiFePO_{4}) batteries are often preferred for stationary solar storage because they",
  "are thermally more stable (safer) and have a longer cycle life", "have the highest cell voltage of all lithium cells",
  "need no battery management system", "use liquid sulphuric acid as electrolyte",
  "LiFePO_{4} has a slightly lower energy density, but it is ==much safer against thermal runaway and gives thousands of cycles==, which suits stationary storage.\n"
  "• LiFePO_{4} → 3.2 V per cell, safe, long cycle life\n• NMC/NCA Li-ion → higher energy density")

Q("Peukert's effect in a battery means that",
  "the available capacity decreases when the battery is discharged at a higher current", "the capacity increases with the discharge current",
  "the voltage rises during discharge", "the battery has no self-discharge",
  "Peukert's law: at ==higher discharge currents the usable capacity is less==. That is why capacity is quoted at a stated rate (e.g. C/10 or C/20).\n"
  "• Lead-acid shows a strong Peukert effect, Li-ion a small one")

Q("The charging method normally used for lithium-ion batteries is",
  "constant current followed by constant voltage (CC–CV)", "constant voltage only at a very high voltage",
  "trickle charging only", "charging with alternating current directly",
  "Li-ion cells are charged at ==constant current until about 4.2 V per cell, then at constant voltage== while the current tapers off. Over-voltage must be avoided, which the BMS ensures.\n"
  "• Li-ion → CC–CV charging, about 4.2 V per cell limit\n• Lead-acid → bulk, absorption and float stages")

Q("In a vanadium redox flow battery, the energy capacity and the power rating can be chosen independently because",
  "energy depends on the volume of electrolyte in the tanks, and power on the size of the cell stack", "it has no electrolyte",
  "it uses lead plates", "its voltage is fixed at 12 V",
  "The ==energy stored depends on the tank volume of electrolyte, while the power depends on the cell-stack area==, so each can be scaled separately — useful for large grid storage.\n"
  "• Flow battery → energy from tank size, power from stack size\n• Suited to large, long-duration grid storage")

Q("A 50 F supercapacitor is charged to 2 V. The energy stored in it is",
  "100 J", "50 J", "200 J", "25 J",
  "E = ½CV^{2} = 0.5 × 50 × 2^{2} = 0.5 × 50 × 4 = ==100 J==.\n"
  "• E = ½ C V^{2}\n• Energy ∝ V^{2}, so the rated voltage matters a lot")

Q("The voltage of a single supercapacitor cell is limited to about 2.5–2.7 V because",
  "the electrolyte breaks down (decomposes) at higher voltages", "the carbon electrodes melt",
  "the separator becomes a conductor", "the capacitance becomes zero",
  "Above about 2.7 V the organic ==electrolyte decomposes==, so cells are connected in series for higher voltage.\n"
  "• Supercapacitor cell voltage ≈ 2.5–2.7 V\n• Higher voltage → cells in series")

Q("When several supercapacitor cells are connected in series, cell-voltage balancing circuits are needed because",
  "small differences in capacitance and leakage make the cell voltages unequal, and a cell may exceed its rating", "the cells must be at different voltages",
  "it increases the capacitance of the bank", "it removes the need for a separator",
  "In series, the same charge flows through every cell, so a cell with ==lower capacitance or higher leakage gets a higher voltage== and may be over-stressed. Balancing circuits equalise the voltages.\n"
  "• Series cells → same charge, unequal voltages if C differs\n• Balancing → passive (resistors) or active circuits")

Q("In a hybrid energy-storage system, a supercapacitor is combined with a battery so that",
  "the supercapacitor handles short power peaks and the battery supplies the steady energy, extending battery life",
  "the battery handles power peaks and the supercapacitor supplies long-term energy", "neither device needs a converter",
  "the supercapacitor can be charged only from the battery",
  "The ==supercapacitor supplies or absorbs fast power peaks (starting, acceleration, regenerative braking) while the battery supplies the average energy==. This reduces battery stress and lengthens its life.\n"
  "• Supercapacitor → high power density\n• Battery → high energy density")

Q("In compressed air energy storage (CAES), surplus electrical energy is stored as",
  "compressed air in underground caverns, later used in a gas turbine", "water pumped to a higher reservoir",
  "kinetic energy of a spinning rotor", "a magnetic field in a superconducting coil",
  "Off-peak electricity runs compressors that ==store air under pressure in underground caverns==; at peak demand the air is heated and expanded through a turbine to generate electricity.\n"
  "• Pumped hydro → water · Flywheel → kinetic · SMES → magnetic field")
# ============================================================ build
_here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _here)
_spec = importlib.util.spec_from_file_location("figsch", os.path.join(_here, "figs-renewable-ch.py"))
_m = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_m)
from mockfig import render
FIG = render(_m.figs(), _here, os.path.join(_here, ".figcache"))

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'([_^])\{([^}]*)\}', lambda m: ('<sub>%s</sub>' if m.group(1) == '_' else '<sup>%s</sup>') % m.group(2), s)
    return re.sub(r'==(.+?)==', r'<mark class="key">\1</mark>', s)
def rich(s):
    return inline(s).replace("\n", "<br>")
def expl(s):
    body, pts = [], []
    for line in s.split("\n"):
        if line.startswith("• "): pts.append(line[2:])
        elif line.startswith("Tip: "): body.append('<span class="tip">💡 Tip: %s</span>' % inline(line[5:]))
        else: body.append(inline(line))
    out = "<br>".join(body).replace("</span><br>", "</span>")
    if pts:
        out += '<div class="pts"><b>📌 Quick recap</b><ul>' + "".join("<li>%s</li>" % inline(p) for p in pts) + "</ul></div>"
    return out

def counts(items, seed):
    r = random.Random(seed); c = Counter({0: 0, 1: 0, 2: 0, 3: 0})
    for q, opts, e, fig, ci in items:
        if ci is None:
            o = [0, 1, 2, 3]; r.shuffle(o); c[o.index(0)] += 1
        else: c[ci] += 1
    return c

outdir = sys.argv[1]
for ch in CHAPTERS:
    items = ch["qs"]
    seed = min(range(1, 20000), key=lambda s: (max(counts(items, s).values()) - min(counts(items, s).values()), s))
    rng = random.Random(seed)
    qs, answers, nfig = [], Counter(), 0
    for q, opts, e, fig, ci in items:
        assert len(opts) == 4 and len(set(opts)) == 4, q
        assert "==" in e, ("no highlight", q)
        if ci is None:
            order = [0, 1, 2, 3]; rng.shuffle(order)
            opts = [opts[i] for i in order]; a = order.index(0)
        else: a = ci
        answers["ABCD"[a]] += 1
        item = {"type": "mcq", "marks": 1.5, "text": rich(q), "options": [rich(o) for o in opts], "answer": a, "explanation": expl(e)}
        if fig: item["figures"] = [FIG[fig]]; nfig += 1
        qs.append(item)
    assert len(qs) == 30, (ch["n"], len(qs))
    tid = "tnpsc-ae-renewable-ch%d" % ch["n"]
    test = {
      "id": tid, "exam": "TNPSC AE",
      "title": "Renewable Energy · Chapter %d – %s" % (ch["n"], ch["title"]),
      "duration": 30, "negativeFraction": 0, "answerNotKnown": True,
      "instructions": [
        "This chapter-wise test covers %s — designed strictly as per the TNPSC / TNEB AE (Electrical) exam syllabus." % ch["topics"],
        "30 questions · 45 marks · 30 minutes. Each question carries 1½ marks. There is no negative marking.",
        "Each question has options (A) to (D) and (E) Answer not known.",
        "Master one chapter at a time. Keep calm, read each question carefully, understand it, and then give your answer. All the best!"
      ],
      "sections": [{"name": "Chapter %d · %s" % (ch["n"], ch["title"]), "questions": qs}]
    }
    out = ("// TNPSC AE (Electrical) – Renewable Energy, Chapter-wise Test %d: %s.\n" % (ch["n"], ch["title"])
           + "// Generated by tools/gen-tnpsc-ae-renewable-ch.py; edit the generator, not this file.\n"
           + "(window.TEST_DATA = window.TEST_DATA || {})[\"%s\"] = " % tid
           + json.dumps(test, ensure_ascii=False, indent=1) + ";\n")
    open(os.path.join(outdir, tid + ".js"), "w", encoding="utf-8").write(out)
    print(tid, "seed", seed, "figures", nfig, "answers", dict(sorted(answers.items())))
