## Update 0.21.1
### Tweaks
* Added popular opinion bonus from Carnal Exaltation tenet parameter to DOL's Brothel duchy building
* Reduced base income of DOL's Brothel duchy building
* Replaced some buildings in Aspasia's Salon and Pleasure District duchy districts with more appropriate duchy building-level ones
* Reduced amount of army spawn by approximately 50-60%, in line with Paradox's hotfix nerfs
* Ensure invalid artifacts for Augment interactions are hidden from view again.
* Removed checks for buildings/districts removed in 1.21 in the special district removal effect for Spatioquake
* Officially depreciate the old Mastery event
* Deflated some gold-giving effects
* Added control values to men-at-arms units
* Fixed one bug related to an `any_county_province` trigger that caused an endless, useless error loop that doesn't actually break anything but annoys me while debugging

# Daughters of Lust 0.21
## Tweaks
### Silk & Silver Related Changes
* Updated buildings trigger to work with districts.
* Updated content pertaining to Unrestricted Religious Special Buildings
* Replaced tax, control and development modifiers with post-1.21 equivalents
* Previous development triggers/effects/modifiers have been changed to either prosperity or province size, depending on context.

### Others
* Synchronised changes in tributary interactions
* Synchronised some changed vanilla triggers
* Retweaked gender law edits to prevent Equal law on Female dominated faiths as default. Sappho's Daughter II compatibility dropped until further noticed for stability reasons.
* Change how mod-added faiths/rites are handled and recognised in the background for better consistency.
* Add holy site decision for Lilithist faiths (such as Leananic or Lilityadharma's Consecrate Holy Gate) will add for every faith in the religion that is either it or an offshoot.
* Bumped max virtues count to 15.
* Added herder-style flavorization for Spatioquake Wasteland "rulers"
* Bookmark characters sans Asena will now start as adventurers even if you don't have Roads to Power, as adventurers(-lite) are now base game
* Temporarily replaced some old vanilla holy sites that Paradox smited out of existence in By God Alone with extant vanilla holy sites
* Removed some modifiers that are not meant to carry over in Talski's Mystical Transition changes' table building
* Restored missing piety/prestige icons in the succubus finder sorter
* Added a missing bracket in faith tenet knowledge history file
* Removed some duplicate localization keys

## Update 0.20.2
### Mystical Transition changes (cre. Talski)
* Own prisoner is now valid target
* Better tooltips/toast when scheme is invalidated
* Improved restoration/maintenance of status quo in terms of titles, laws, stats, hooks, dread, tyranny, etc., with an increased level of granularity in tracking.
* Offsets any short reign penalty the female counterpart may have with a reciprocal opinion boost, as well as preventing grief over a "death" that has to happen for mechanical purposes
* No longer spawns female-counterpart if scheme fails, leaving no excess dead bodies.
* Keeps any vanilla and DOL-based nicknames, modifiers, focuses, etc.
* Can customize transition settings through a decision, with the following choices:
  - Children: per child (default) / always her / always their real mother
  - Opinion cushion: full (default) / positive only / off
  - Copy memories: on (default) / off
* Takes into account more relationship types, such as elder/disciple, ward/mentor, slave/slave owner (from Carnalitas)
* Thanks to the work of the UGC team, original vessel will no longer have parents or a house.

### Other Tweaks
* Rebadged the gender laws override, with Sappho's Daughter II compat reduced as the mod has not been updated from 1.16
* Sexual Power cost on scheme execution for Mystical Transition dropped from 100 to 50 (phase maintenance unchanged)
* Sexual Power cost for Miracle Birth dropped from 100 to 80 (and 80 to 60 with the right dynasty perk)
* Heresy Timer gamerule disabled as the rest of the mechanics it's made for has been disabled with By God Alone
* Reconfigured the Xuansu/Tantric Sex Attain Immortality visibility requirements
* Fixed Koreanic pantheon not having the color stripes
* Added forgotten Tengri synergy
* Reveal True Colors more likely to be taken by eligible AI.
* Improved checking logic for Asena's Gokturk decision, which now takes into account counts whose liege is a tributary of a tributary, but themselves are not tributaries.
* Trimmed Khadimist & Valfreya descriptions because Paradox are cowards and won't allow rites to take complex datatypes.
* Valfreya will now be able to integrate Rome as a holy site.
* Refactored DOL holy sites in code, as well as removing all the Babylonia variants as we don't need those anymore
* Uses Succubus Patron instead of Faith's High God for localization of Return Lilith to Babylonia decision, to avoid stuff like "return God to Babylonia"

## Update 0.20.1
### Tweaks
* **Cleanse Court** now also cleanses all infectees at an activity hosted by the caster.
* The old *Major Succubus Count* counter has been depreciated - now uses a script value and considers every succubus of at least Duchy-tier, or otherwise has >100 Sexual Mastery to be "major"
* The Proseltyse interaction used in Deirdre and Gisele content is now made a common interaction for visibility
* **Drain Prisoner** now appropriately expires the flag after 2 years, the cooldown period, to allow a prisoner to be drained through the ability again.
* The Expedition interaction will now show up even if ruler has no valid sites to visit due to all sites in their sub-realm being recently visited.
* The **Reassert Personal Destiny** decision now allows refreshing an editing of rite.
* Fixed holy site handling in the **Embark on Trial for Tail** decision for Fox Spirits
* Rewrote the special effects duing **Embark on Trial for Tail** because the old modifiers boofed itself for some reason
* Rewrote prostitution requirements for better compatibility with Carnalitas Prostitution Reimagined - now solely increases the cutoff age if you are a succubus, fox spirit or otherwise has an immortal trait
* New game rule option to nerf Asena, preventing her from getting free handouts and making her slightly weaker, as well as delaying her scripted Conqueror event, which will not fire if nerfed. Note that this doesn't prevent vanilla's regular conqueror pulse from giving Asena conqueror instead.
* Rewrote gender laws to account for vanilla changes as well as Hyperdulia tenet.
* Add a generic holy relic into eminent holy sites of Lilithist faiths so that they are active.
* *Natural Desire* doctrine no longer makes Lust a virtue, only has no malus.
* Fixed an effect in the Paris holy site being negative value instead of positive.
* Forcefemmed lowborns as a result of **Mystical Transition** should no longer be forced into Akom faith by default due to scoping errors
* Additionally edited and rewrote some other triggers related to faith/rite doctrines
* Gisele aspiration now checks for Chalcedonian faith counties, as well as Catholic if the Schism happened.
* Gisele will now be properly removed from the clergy if chosen any aspiration that removes her nunhood, allowing marriage again.
* Consecrates Caesar as a Divus for Hellenism
* Mod-added faiths now have known tenets based on their original mainline counterparts, with some modifications

# Daughters of Lust 0.20
## Features
### Worldrender
* After a sufficient number of Expeditions, a somewhat strong Succubus or Fox Spirit can get prompted about the Worldrender. Reaching 200 Succubus Mastery or 7 Tails allows conclusive decision
* Has a choice to either allow Spatioquakes to be unleashed, rendering counties into recolonizable wasteland, or not and keep a powerful artifact for yourself
* Spatioquakes have a chance to be set up every year if there exists a succubus with 200 Mastery or a Fox Spirit with 7+ Tails. When set up, it will go off after a number of days, which will be notified.
* Succubi and Fox Spirits have some options to manage a pending spatioquake:
  * Ward Realm: Protect your realm from the impact of a spatioquake
  * Dampen Quake: Remove some counties from affected area, outside of epicenter
  * Harness: Use great amounts of Sexual Power/Essence to harness the power of a quake into a charge that can be unleashed on any one county of choice.
* You can set how long a spatioquake hits after getting a warning, and how long after one can it be fired again.

### Colonization
Inspired by AGOT, Godherja and LotR RIE wastelands.
* Counties rendered inhospitable by a spatioquake is open to Colonzation
* Rulers bordering a wasteland county or within 62500 squared distance of it can colonize
* Each ruler can have at most 1-3 colonies personally, scaled with ruler tier
* Colonization progress tracked by story cycle
* Colonies take on the colonizer's culture and rite, unless chosen otherwise through event.

## Tweaks
### CK3 1.20 'Crozier' & By God Alone-related Changes
* A ton of changes from Faith to Rite scopes - I genuinely cannot write them out because there are so many.
* Restructuring of doctrines, and binning some placeholder doctrines once used to govern cross-religion hostility
* Doctrines now have divergent values as well.
* Old religion groups, outside of Lilithist, has been REMOVED.
* Old DoL faiths are mapped to specific single-rite Faiths within the intended religion (Madeleinist and Maromil being Christian, for example).
  * This is done to preserve holy sites, as holy sites are faith-level and not rite-level.
* Changed `has_doctrine` for tenet to `has_tenet`, as per Crozier structure
* Updated succession law structure to fit the new structure introduced in Crozier
* The old heresy and mend schism clone decisions have been rendered obsolete
* Scholar trait doesn't exist anymore and has been replaced by Erudite
* Bumped number of virtues/sins traits from 7 in vanilla Crozier to 10 so that Lustful can make it sometimes.

### Others
* [POD] Bookmark characters will no longer lose their DOL faith on startup.
* Cambion tutorial event will not happen for non-player succubus conversions, preventing spam of random lowkey cracked female witches.
* Succubus revelation big event now limited to Duchy-tier or higher succubi to prevent spam from unlanded succubi.
* Properly ported over the Lust doctrine tree from Dei

## Additional Attribution
* Spatioquake icon from the Noun Project
* Spatioquake decision art from Scenes Design ——BOUNDARY APOCALYPSE by D. Rock-Art (https://www.artstation.com/artwork/wy0Vg)

## Update 0.19.4
### New Powers (Courtesy of Talski)
* **Cleanse Court:** 110 Mastery Level. Spend 100 Sexual Power to cleanse every member of the court of any disease.
* **Bestow Plague:** 150 Mastery Level. Spend Sexual Power (100-200, scaled based on plague intensify) to bestow a plague on another ruler's realm, with chance to backfire.
* **Purify Realm:**  150 Mastery Level. Spend Sexual Power to ward the realm against any pestilence for five years.

### Other
* Tweaked the overriding of the Carnalitas make love interaction to hopefully entice the AI into using it more
* AI should use Augments more often if they have them
* Succubus rulers with the Carnal Tribute law can now choose to have tribute be informed silently via the message feed instead of through letter event and arrival event, through a toggle in the same self-character interaction used to toggle gender of carnal tribute accepted.
* A new gamerule to limit gaining Succubus Unique artifacts to succubi and fox spirits only
* Clarifying tooltip as to who would lose opinion of you in Establish Lustborne Matriarchy
* Establish Lustborne Matriarchy, as well as effects that grant Renown now accounts for Hegemonies
* Minor code optimisations

### Additional Attribution
* New plague interactions: Plague Doctors by Crestarium (https://www.deviantart.com/crestarium/art/Plague-doctors-875289359)

### 0.19.4.1
* Removed excess closing brackets in the rewritten Lustborne Matriarchy decision
* Properly pruned dummy tier 4 genetic traits that is only included for compatibility features with Elf Destiny

## Update 0.19.3
* Appropriately apply the No Failures augmenting rule
* Adjusted price for Hanging Gardens special project, so that it is now very expensive instead of prohibitively expensive
* Restored the Common Yakshi MaA icon
* Highly reduced likelihood of the Lock of Hair event, and make it only possible to happen at least after 20 years
* Augments are now flagged as trash artifacts to greatly reduce its gold value when destroyed
* Capped gold reward from Reliquaries to 1200 gold.
* Bloodline traits will now only be inheritable by daughters.
* Updated even more buildings for Unlocked Religious Special Buildings

## Update 0.19.2
### Religion
* [Carnalitas Dei] The Lust doctrine category has been ported to Daughters of Lust, freeing up religions that are currently using the base-game Carnal Exaltation to have a different tenet.
  * Serpentine: Alexandrian Catechism / Islamic Rationalism
  * Maromil: Mendicant Preachers
* [Medieval Matriarchs] Some faiths will now have a pre-set Lesbian Marriage doctrines if Medieval Matriarchs is loaded
* [Divine Prostitution] The Prostitution clergy function doctrine has been ported over. Having it will allow for a wider pool of targets in the Brothel decision, among other things. Most functionalities will remain in Divine Prostitution.
  * (0.19.2.1) Defined conditions so that the pope doesn't use Whore Theocratic.
* Consolidates the two hidden Steppe Tolerance doctrines into one.

### Artifacts
* Augments now have a shelf life - 10 years for common, 20 for masterwork, 40 for famed, and 100 for illustrious rarity.
* AI now has lower chance of rolling Augments and Artifacts from reliquaries and expeditions. Chances of AI getting Augments are further decreased if they possess more than 12 of them at any one time.

### Other
* Refactored the Visit Brothel event so that it properly clears out the list and not include men in women's list (and vice versa)
* Back-added Japanese localization for religion, which apparently has just been straight up missing??? Additionally reworked some translations to account to janky markups.
* Added filters to sort by ascending/descending order in the Roll of Sistrens. Categories include: the six stats, sum of all stats, succubus mastery, piety, prestige, rank, opinion.
* Adjusted Deirdre and Aspasia's compensated prowess for old age.
* Slightly rewrote the faith scattering code so that it will not spam 'context switch failed' errors anymore.
* Slightly rewrote some script values so that it will stop erroring out 
* Add hotkeys for the five left sidebar buttons, being Alt + Q/W/E/R/T respectively from the top down.
* Removed the "this DLC always shows up as disabled" blurb
* (0.19.2.1) Some Chinese loc adjustments and additions thanks to Lady Lex.

## Update 0.19.1
### Autervelt changes
* *Learn Auterveltin Arts* interaction: If you have a courtier/vassal with the Auterveltin Arts trait, you can pay some gold, prestige and Grace (scaled with AA trait experience) to train a female courtier or vassal in your court (including you, if applicable).
* Kill the Autervelt regent stand-in if you choose to back out of carnal sacrifice.
* Autervelt-generated courtiers and leaders will now mostly be of Lilim culture and of the Auterveltin dynasty.
* Autervelt Invasions when victorious will properly destroy the temporary title and usurp the de jure duchy where the invader settled in
* Autervelt Invasions will now also shatter hegemonies (if exist), and if targeting a Hegemon, will claim an entire kingdom instead of just one duchy.
* Autervelt Invasions now start at the requester's capital, not the target.
* Reduced Autervelt Invasion levies, but buffed MaA count, especially on higher-tier targets.

### Other
* Regular Grand Debauches will no longer cause adultery drama.
* Refactoring certain triggers into scripted triggers for modularity
* Some localization changes to apply game concepts more consitently.
* New game rule on whether you should be able to use the active Immaculate Conception interaction on yourself or not.
* New event localization for when self-fertilization from Immaculate Conception is occuring.
* Fixed Miracle Birth babies with slave mothers not being assigned a slave owner properly, thus leading them to be a perpetual slave that can't be freed.
* Tuned down AI frequency/willingness to go to Expeditions. Additionally, AI rulers are only allowed to go on Expeditions once every five years, regardless of Ruin cooldown.
* Make sure Asena's Kokbori feats do not duplicate on the duchy level.
* Decisions previously requiring Lilityadharma will now allow divergent faiths from it to take said actions. 
* AI Succubi will no longer reveal self willingly if a lowborn, and will rarely do so if they aren't at least Duchy tier or above.
* [Elf Destiny] Alter Self can upgrade Beauty and Physique trait to Elf Destiny's own level 4, as well as transferring between different types of Beauty traits provided by ED.

# Daughters of Lust 0.19
## Features
### **Daughters of Lust: Augments & Artifices**:
* Introducing the newest Daughters of Lust module, **Augments & Artifices**: Upgrade your artifacts with powerful Augments to enhance them further!
  * Added several types of Augments, based on each stat, as well as a special *Lilybloom* type. These can be gained from Reliquaries, Expeditions, Refactoring low-rarity artifacts, Antiquarian task or purchasing from the Autervelt.
  * Artifacts of Famed or Illustrious rarity can be Augmented, while non-Unique artifacts of Famed or lower can be Refactored into Augments
  * Increased chance of failure which each successive Augment, with a low (but very real!) chance of losing *both* the Augment and the Artifact.
  * Augmented artifacts increase the amount of Grace gained when gifted to the Autervelt
  * Antiquarians can passively find Augments, more successful with higher aptitude.
  * Dedicated sidebar button for ease of access.
* **Kökböri**: Asena now starts with a powerful weapon artifact that can be upgraded further through Feats attained from creating kingdoms, empires and winning wars.
  * You can gain at most 18 Feats: one from duchy, eight from kingdom, four from empires, four from number of offensive wars won, one from hegemony
  * Each Feat allows you to choose between three of six randomly-picked categories of buffs.
  * ***This is not a replacement for the Augments - you can augment Kökböri.*** However, if you Critically Fail an Augment on Kökböri, the artifact is lost forever and you will no longer gain Feats.
* Gisele start with a (pretty weak) Nun Habits artifact that you can use to get her nun robes back at any time.
* Adapted custom faith icons from Faith Icon Collection - over 300 extra faith icons for you to use for your custom faith!
* Added a new pagan faith - Freyjukjorinn.
* Added a new MaA - Huldufolk for North Germanic and/or Freyjukjorinn adherents. Considered Lesser Demonic unit. Effectively Bondi but slightly stronger, and much more so in forest/taiga/jungle and winter.
* Added Korean pantheon.
* Added one new Lustborne worship option, asking the question: What if Eve was, according to some early rabbinical studies, sexually liberal, and thus had sex with Lilith and may or may not have at least one child together?
* New cultural names for succubus for North Germanic and Sámi: Hulder and Ulda respectively. Both use Lilith as patron, based on a fairly crackpot legend that the hulderfolk were children of Lilith that God hid away. Alternatively Huld, but Lilith is funnier.
* More font options to replace Milonga in Japanese, Korean and Simplified Chinese
* Added gamerule to allow removing religion and tech requirement from religious special buildings, which was in fact a standalone module also on Steam Workshop!

## Tweaks
* Edited defines to allow higher children cap and a greatly increased children cap for players (in excess of 100). Theroretically you can have even more, but I'm not going to be responsible for your UI not loading.
* Asena now starts with the counties of the duchy of Talas Alatau at max fertility.
* Unfuck some borked antiquarian aptitude checks
* New gamerule to disable creation of Cambions.
* Fixed Ius Carnalis not applying if you unlocked it via dynasty legacy and culture does not have Succubus Lords
* New icon for Pantheon
* New texture for Sexual Power/Essence bars, as well as GUI refactoring allowing all the side-buttons to be part of a single widget.
* Fixed broken achievement for 100 Sexual Mastery levels.
* Rewrote some compatibility stuff with Carnalitas Arousal Framework and Princes of Darkness, and hopefully the game will scream at me less.
* Fixed Aspasia's regent aspiration not completing
* Modified some vanilla effect tooltips to support decimals.
* Modified Artifacts window to support a scrollbox, to be able to visualise more modifiers.
* Fox Spirits will now be able to cure elderly traits with Shapeshifting, and will lose these traits when they reveal themselves.
* Fox Spirit trait has the `is_immortal` flag (as a means to not get elderly traits). ***You still need to be a Celestial Fox to be truly immortal***
* Overwrote the pregnancy portrait triggers. You'll see why.
* Unique Succubus Artifacts adjustments/buffs:
  * *Heart of the Auterveltin*: +20% Sexual Power capacity
  * *Arc-en-Ciel/Nordljoss*: +1 Sexual Power gain
  * *Venom of the First Serpent*: +5% Hostile Scheme Success Chance
  * *Testament of Lilith*: +1 Intrigue
  * *Panoplia*: +3 Baseline Dread
  * *Tanin'iver's Fang*: -1 Martial, +1 Prowess, +5% Knight Effectiveness
* Fixed Pagan Arabic pantheon being borked
* Added a debug command to increase succubus mastery at will
* Change localization for baobhan sith custom name - now "baobh-sith", because baobhan sith is the plural form.
* Updated some previously untranslated contents from 0.18 for other languages, powered by Google Gemini and the 1 year free plan I got by claiming that I am still technically a uni student at the time of signing up.
* Updating criminal/shunned trait in faith trigger syntaxes
* The 'the Succubus of <location>' nickname is now restricted to landed characters only, as it checks on capital province which landless characters obviously do not have.
* A litany of mỉnor bugfixes I can't for the life of me remember.

## Additional Attribution
* Huldufolk MaA: Huldra Series by Stephanie Cost (https://www.artstation.com/artwork/JlQyqd)
* Faith Icons: From the mod Faith Icon Collection (https://steamcommunity.com/sharedfiles/filedetails/?id=3277534576)

## Update 0.18.5
### Ninetails
* Fox Spirit Tail XP gain on a successful seduce and soul devouring is multiplied by a factor of three.
* It now takes 10 years (previously 20) to gain enough passive XP for a new tail, with optional game rule for 5, 10 or 20 years.

### Story Cycles
> With CK3 1.19, select story cycles now have a visualisation component in the Situations tab.
* Visualisation for Aspirant and Fox Spirits
* Succubus story cycle will also additionally display Miracle Births and Cambions, just in case some of them are not in your court and/or not registered as your child.

### Culture
* Added a new cultural tradition: Pleasure Paradises (as well as a Japanese equivalent, Ephemeral Paradises) - works effectively as a slightly stronger Gardeners/Ephemeral Grace and unlocking construction of the fourth tier Brothel duchy building
  * There's also Succubus Primacy, but you're not supposed to get that. No, no.
* Added a Lilim culture, representing antediluvean succubus culture. No character starts with this culture, and it also starts with no technology. Comes with its own heritage, language and name list.
* Succubus rulers in cultures with the Succubus Lords cultural tradition may now choose to not have the Carnal Tributary law by default.

### Buildings
* Brothel duchy capital building now gains additional income if faith has:
  * Carnal Exaltation/Carnal Mysticism (Carnalitas Dei)
  * Male/Female Adultery Accepted (Vanilla)
  * Clergy Prostitution (Adroit's Divine Prostitution)
* Reduce gold cost for Dar al-Izz by one third
* Hanging Gardens great project now has a +10% Renown

### Abilities
* Succubus Breastfeeding now costs 20 Sexual Power, but now able to randomly cure a physical disability trait (except Giant).
* Moved Infirm to Regenerate ability, as well as allowing Regenerate to get rid of other elderly traits introduced in 1.19
* You may now choose specifically to not corrupt one person ever again as a futanari succubus, instead of having to reject ever doing it at all.

### Religion and Pantheons
* Added two new faiths:
  * Himedo: A Shinto splinter that venerates the female kami and the proclaimed sacred divine bonds between them, originating from the story of Amaterasu and the cave, and Ame-no-Uzume's sensual (allegedly naked) dance that caused such a commotion that it lured Amaterasu out.
  * Siddiqa: Essentially a Sunni equivalent to the Khadimists, Siddiqs believe that it was the Prophet's wife Aisha who was the one blessed with the knowledge by Lilit instead, and cryptically hid it through the hadiths.
* Proclaim Divinity of Self will now remain available on creation of a new faith if your previous faith also has access to it.
* Added a bonus to Japanese pantheon synergy bonus.
* Added Pagan Arabic pantheon.
* New icon for Eosphoros
* Included Himedo holy sites into Lilithist holy sites requirements 

### Other
* Added a new legacy track, Lustborn Divinity
* Rebalanced gold expenditure in some travel events to cap at some point.
* House Aspiration levels that grants Influence on sex will no longer have the influence-granting effect double-fire.
* Asena will automatically become head of the Ashina house on gaining a Kingdom-tier title in the 867 start date.
* Gisele can now use the Proseltyse to the Masses self-interaction if choosing the aspiration to spread Christianity. This self-interaction is also 1/3 cheaper.
* Gisele's Proseltyse aspiration now requires 30% more Catholic counties, instead of 40%
* Make Gisele a year older to lessen the waiting around, as well as giving her slight stat boosts.
* Gisele now keeps her nun robes. That physician robes looks fucking stupid, I'm sorry.
* Refactored Aspirant checking logic. Aspirant will now also show on the new story cycle visualisation.
* Hopefully significantly reduced errors regarding missing traits
* Slightly reduce passive transformation rates
* (0.18.5.1) Added adopting Arabic Pagan pantheon
* (0.18.5.1) Added English placeholder localization for 0.18.5 content for other languages
* (0.18.5.1) Fixed errant trigger that prevents using Regenerate to cure Clouded Eyes
* (0.18.5.1) Reverted some localization goofs
* (0.18.5.1) Reverted some on_action changes that intefered with Seduce scheme usage as a revealed succubus. 
* (0.18.5.2) Fixed errors with decision/scripted gui that checks for adopting Arabic pantheon making it unchoosable
* (0.18.5.2) Reduces cost for Autervelt Invasion from 15k to 12k
* (0.18.5.2) Autervelt-associated character templates as well as the Cambion Witch should now be succubi.
* (0.18.5.2) Revealing your succubus nature will cleanse yourself of any old age trait you may have.
* (0.18.5.2) Refactoring the Fetishes/Lactation widget GUI
* (0.18.5.2) Historical characters are now coded to be bisexual, as well as getting regularly cleansed from old age traits.

### Grand Debauch/Orgy Changes (0.18.5.2)
* Now also give out Legitimacy and Court Grandeur reward, as well as opinion with other participants.
* Instruments option now scale end of activity rewards.
* Faith also affects end of activity rewards, with a faith seeing Lustful as a sin *reducing* Legitimacy and Court Grandeur.
* A new activity option now allows you to either invite only men, women or both.


## Update 0.18.4
* Imam Ali Mosque is overwritten from vanilla to remove the stealth requirement of having to be of Islam religion, so that Khadimists can also use them.
* Abrahamic Lilithist religions as well as the Children of Hermaphroditus will be able to enable Babylon as a holy site through the Return Lilit(h) to Babylon decision.
* Succubus/Fox Spirit exclusivity gamerule now properly applies to certain events.
* Resized certain icons so that ck3-tiger will stop screaming at me.
* Succubus tiered icons will now have rainbow-prisms denoting levels, from 1-5.
* [Dei Integration] Making sure sex count for Xuansu immortality is incremented. 
* [Mundi] Fixed Inviting Waifus decision inviting men for lesbian rulers with gamerule to match sexuality
* [Mundi] Fixed inviting waifus having Akan culture/Akom religion for landless rulers. Should now take culture/faith of the location you currently are in.
* SuccinctScrivener fixes:
  * `carnm_tradition_polyamorous` now has the `adultery_always_accepted` parameter, and will now work more seamlessly with vanilla functions.
  * Re-sync `zz_dol_override_tributary_interactions.txt`
  * `dol_dominance_revolt_effect` also updated to exclude barons
  * Correcting bugged trigger in `dol_succubus_realm_rebellious_vassal_trigger` not working as intended, following a previous report.
  * Grand Debauch activity options now actually cost treasury if you have a house aspiration that allows you to host them using treasury.
  * Empowered, Emboldened perk no longer gives the modifier to all highborn succubi, only those of your dynasty, as intended.
  * Improved sanity checks for Extreme Perils events.
  * Improved blocking dummy mother from leaving in succubus miracle births.
* (0.18.4.1) Fixed Autervelt phase not properly changing, due to a change from lowercase to uppercase flag names
* (0.18.4.1) Slightly buffed Dragonewts
* (0.18.4.1) Buffed Asena. 
* (0.18.4.1) Barons and herders should no longer be eligible for aspirant pulses.

## Update 0.18.3
* Updated more lewd emblems for Lyskorie's Lewd Emblems - we reached 800!
* Hanging Gardens now use the Great Project system, allowing you to use the Grand Temple for Lilityadharma.
* Fixed Autervelt Request Lustborne Artifact no longer available after first use, and wrong tooltip when unavailable.
* Fixed some issues with eviction/revokation events always firing with Extreme Perils events, even if you aren't supposed to be evicted/revoked. (thanks SuccinctScrivener!)
* The Dominion of Lust gets a special event when it takes the county of Kufa (which contains Babylon)
* Turning al-Hila/Babylon into a castle holding (via first-time Return Lilit to Babylonia, or Dominion of Lust) now gives it a custom CoA, and also makes it county capital.
  * ***NOTE:*** If you choose to move your capital to Babylon with the Dominion of Lust Babylonia event, save and reload the game for the player realm shield on the map to load properly - the `set_capital_barony` effect behaves rather weirdly when combined with capital moving.
* Some specific founders of the Dominion of Lust will unlock pre-set CoAs
* Lysandra (the Hermaphroditus lady) will now have a pre-set dynasty/house/title CoA, and will no longer be a nun if player recruits her as courtier.
* Changed every mention of the city of Babylon as "Babylonia" into "Babylon", as "Babylonia" refers to the political entity centered around the city of Babylon, not the city itself.
* Fixed Slavic pantheons not available outside of unlocked regions even after taking the Adopt Pantheon decision.
* Updated Chinese localization.

## Update 0.18.2
* Revealed Non-Celestial Fox spirits will have, in general, 30 more years of life expectancy.
* Lyskorie's Lewd Emblems #684 onwards should properly show up now.
* [AUH, Japan] If you are of Sensuality house aspiration, you get a clone of the Invite to House Bloc and Demand Change Aspiration effects that are meant to work with Sensuality house aspiration in mind.
* Houses can also have Sensuality house aspiration if the leader of a House Bloc they are part of also has the Sensuality hosue aspiration.
* Cleopatra no longer a loose noble family title but properly an Egyptian vassal if playing with Administrative Egypt.
* (0.18.2.1) Fox spirits should no longer have crusty ass looking portraits with age - should more or less look ageless, succubus-style (barring a few wrinkles here and there).
* (0.18.2.1) Gisele will almost always be an adventurer if the player doesn't start as her.
* (0.18.2.1) Becoming a Celestial Fox will now set your immortal age.

## Update 0.18.1
### Ninetails
* Fixed some requirements tooltip not showing up in Fox Spirit lifestyle due to the tooltip being coded as a modifier instead of an effect.
* Fixed Seek Enlightenment decision not available for secret foxes due to a usage of `>` instead of `>=`
* Ability interactions should be available again - turns out `is_available` is a bit wack.
* Ruler designer foxes should get properly initialised now.
* Properly implemented Esoteric Cannibalism ability perks.
* Slightly buffed tail experience and lifestyle XP gain on seduce (and by proxy, on devouring through non-Imbibitor Animae means)
* Character portrait will now show fox ears and tail(s) on the Enlightenment trial event.
* Fox spirits should no longer be forced out of prostitution by 45, as well as not being targeted by Aspirant events.
* (0.18.1.1) Fixed tail level-related triggers not working for secret foxes as it tracks trait XP, which a secret fox would not have.

### Other
* Drain All Prisoners now a decision - will drain all eligible prisoners until you run out of people to drain or hit Sexual Power cap, whichever comes first.
* Fixed the Shokan Japanese domicile building line incorrectly referring to itself as needing the Service house aspiration in the requirement tooltips.
* Added a gamerule allowing for optional Lilithist faith spawning on the map on start.
* Relocated the Ryukyu permanent expedition site to Usuki, the alleged location of the cave Amaterasu hid in, and Ame-no-Uzume doing her (allegedly) erotic dance; Tsushima site is also replaced with St. Catherine in Sinai.
* Succubus Realms mapmode now available in observer mode. Expeditions unfortunately still require scoping to a character during observer.
* Trimmed an unusued effect block from Asena's story cycle used for checking an aspiration's completion.

# Daughters of Lust 0.18
## Features
### **Daughters of Lust: Ninetails**:
* Introducing DOL's newest module, **Ninetails**: Fox Spirits are now part of DOL - build up your longevity and attain tails in your quest for immortality.
  * Utilises the XP track system and decimal-pointing XP to keep track of years (and tails) - every octant of the bar represents gaining a tail, starting at 1 and ending at 9. You are required to complete a Trial to unlock gaining more trait XP (and subsequently gain more tails). On gaining nine tails (and maxing out the trait XP) you can become a Celestial Fox and effectively become immortal.
  * In a divergence from real-life fox myths, you gain (enough progress to gain) a tail every 20 years, instead of 100, and can also expedite this process by succeeding in Seduce schemes. This is a change made for the sake of gameplay, as no sane person would play a 1000 year long CK3 game.
  * A Fox Spirit Lifestyle has been introduced, in which buffs and abilities related to the use of Essence (a Fox Spirit-exclusive currently not dissimilar to Sexual Power) can be unlocked over time.
  * Essence is gained passively every half year, and capped by the number of tails you currently have. While you can gain Essence through sex (scaled with learning), this is only possible every six months (shortened to three months with a perk in the new lifestyle).
  * Similar to succubi, you have an option to start with a starting scenario. While it is intended that you are exclusively a succubus or a fox spirit, game rules exist that allow you to be both. In this case, in certain functions that both share (such as Draining), the succubus variant will supersede the fox spirit one.
  * You can still attain annual "experience" and tails as a secret fox, and your Essence limit will also be applied normally - however, you will not benefit from actually having the trait.

### Shambhala Hegemony
* **Assert Shambhala Hegemony**: ***With Legends of the Dead***, when completing the legend seed given by forming Shambhala, the holder of the Shambhala empire will be given a choice to elevate Shambhala into a hegemony either through military force or through internal harmony within 100 years.
  * **Bellicose**: Assert your hegemony-ness by winning wars against others, maintaining a strong military presence, and instill dread on your own subjects.
  * **Inward**: Assert Shambhala's place as a spiritual hegemon by maintaining spiritual homogeneity, improving development, county control and low dread
  * Both paths also have their passive progress impacted by territorial integrity (how much of de jure Shambhala is held), legitimacy, long reign and not embroiled in a civil war.
* One can also turn down an attempt to hegemonise Shambhala and attain simple rewards as was previously.

### Extreme Perils (suggestion by @hentral)
An optional gamerule now brings extra difficulties to revealing or being revealed as a succubus:
* Rulers within diplomatic range that are hostile towards will gain a *hefty* opinion penalty towards you, and some may even try to slay you.
* If you are a vassal, your liege may decide to banish, imprison or force you to abdicate.
* Landed rulers may face a revolt from succubus-hostile vassals.
* If you are an adventurer, you will lose any non-criminal contracts and any not issued by a ruler sympathetic to succubi. You will also not get random contracts nor be able to spawn contracts via holding visit in a county perceived as hostile.

### House Aspirations:
#### Mandala - Aspect of Desire
* Requires House Head to be a succubus or a fox spirit to adopt.
* More or less lean Learning, which none of the other Aspects covered, but you also get an increasingly powerful modifier depending on how many lovers you have, depending on your Aspect level.
* As Mandala aspects are rather restrictive in terms of modding capabilities, essentially treat this as Aspect of Creation with different buffs - the various mandala events you get will lean towards Creation, as well as requirements for the Rite of Worthiness to upgrade your Capital Temple Complex

#### Merit (Celestial/Meritocratic/Merit Khanate) - Sensuality
* Requires House Head to either be female, a succubs, a fox spirit, Lustful, Seducer, Prostitute or have a faith that exalts lust.
* Bonuses include Domicile Income, Attraction Opinion, Poet trait experience, Personal & Political Scheme Growth bonus, and Influence gain on sex.

#### Japanese - Sensuality
* Requires House Head to either be female, a succubs, a fox spirit, Lustful, Seducer, Prostitute or have a faith that exalts lust.
* Bonuses include monthly Influence, Attraction Opinion, Intrigue & Learning bonus, Initial Personal & Political Scheme Chance bonus, and Influence gain on sex.
* Also unlocks the Shokan, a Japanese domicile-exclusive line of buildings representing a brothel (and later Yuukaku - red light district), which also grants access to the Visit the Brothel decision in the same vein as the Brothel duchy building.

#### Administrative - Sensual Seducers
* Requires House Head to either be female, a succubs, a fox spirit, Lustful, Seducer, Prostitute or have a faith that exalts lust.
* Bonuses include Personal & Political Scheme Growth bonus, hastened Romance and Seduce schemes, Attraction opinion, and Influence gain on sex.

### Carnalitas Mundi Integration
* Carnalitas Mundi has been fully updated for CK3 1.18 and integrated into Daughters of Lust. A standalone updated version of Carnalitas Mundi will also be updated alongside.

### Others
* **New Bookmark Character:**
  * **Asena**: The mythological she-wolf and progenitor of the Turkic peoples of the steppe. Includes aspirations to restore the Gokturk Khaganate (as a hegemony), spread Umay/Lilitism or give birth to a diverse cultural host of succubus daughters.
* New faiths: 
  * Lilityasampradaya, a Lilit-ised form of the goddess-centric Shaktism tradition, focused on South East Asia
  * Xuansu, originally from Carnalitas Dei: a tantric and sensual Daoist school
* Split Lilityadharma into its own Dharmic family, named Raticarya.
* Umayist now has its own version of succubus opinion doctrine with different buffs and virtue traits.
* You can adopt Lilityasampradaya if you fulfill certain conditions as a Hindu ruler.
* You may now convert to Umayist and Lilityadharma through random travelling, as was with Maromil/Madeleinist/Khadimist.
* Succubus Mastery modifier has now been modified into a scaled modifier, scaling using the Succubus Mastery Level variable. The Seasoned variant of this modifier has been depreciated.
* A Succubus Awakening scheme is now available at 100 Sexual Mastery levels: meant to be a faster, Learning-based scheme for awakening succubus powers in a character with succubus ancestry.
* A Demonology Ascension scheme is now available at 100 Sexual Mastery levels: Increase a demon's attunement and power with its host using the scheme.
* Gisele's Aspirations will now generate an Important Action notification.
* You can now actually consume succubus yogurt, sushan and kumis.
* "Lilithist Holy Sites" are now Points of Interests, as well as Expedition Sites. These are toggle-able through a gamerule.
* You can now form the Western Gokturks (as the empire-tier Onoq Khaganate) and reform the First Turkic Khaganate (as a hegemony, through a special GoK-esque decision). Reforming the First Turkic Khaganate acts as an alternate to, and effectively also completes, the Greatest of Khans story cycle if Khans of the Steppe is active. Much as the Greatest of Khans decision, you also have a 75 year deadline. Non-Khans of the Steppe owners will also have access to formation decisions, but none of the usual KotS related goodies such as men-at-arms and the like.
* Bookmark succubi has been given a pulse event that should clear out Infirm every once in a while to make sure they don't unceremoniously die in two years. Looking at you, Deirdre.
* Owning a Brothel duchy building or a Shokan Japanese domicile building will now also allows the usage of the Recruit Courtesans decision.

## Tweaks

### Autervelt
* The Autervelt interface now uses the game's data type to break down the monthly Grace gain value, instead of an ungainly mess of scripted GUI checks that is a nightmare to maintain and add to. The breakdown is also now included on the Autervelt button's hover tooltip.
* Autervelt interface is now visible in observer mode.
* Fixed scoping errors for certain Autervelt interactions
* Autervelt punitive expeditions will now spawn relatively close to the offending ex-tributary, instead of in Reykjavik and wandering half the way around the world.
* Slightly nerfed Autervelt punitive expeditions' max army size.
* Autervelt phase change will no longer double dip.

### Faiths & Religions
* Decision to make succubus virtuous and proclaiming yourself as equal to Lilith has had the personally controlled holy site requirements dropped from 3 to 2 (@Zodiarch - while I cannot completely remove the requirements, lessening it is possible, as some faiths just have very weird holy site placements.)
* Mount Paektu/Changbai, Usuki and Fuji will provisionally count as "Lilithist Holy Sites" despite no DOL religion using them in 0.18, for the sake of geographical distribution.
* Update Pantheon window so that the Norse/Chinese/Japanese pantheon category sections and/or their respective Latin/special character toggles will not randomly linger around if you're not meant to see it.
* Moved the Succubus Opinion doctrine back to being a "special" category doctrine for visibility reasons in the Main tab. Let's hope it doesn't fuck up virtues this time.
* Added the previously debug-only "view Lilithist holy sites" mapregion viewer in the Proclaim Equal to Lilith decision.
* Every instance of "Lilitya" mentioned as a singular figure in Lilityadharma has been changed to "Lilit" in accordance with Lyskorie's newfound understanding of Sanskrit suffixes.
* Eosphoros, Serpentine, Hermaphrodite and Creitem Leannan now has the Local Rites pilgrimage doctrine.
* Khadimist now has the Hajj doctrine
* Khadimist now has No Anointment coronation doctrine, to be more in line with other Muslim faiths.
* Cleaned up a duplicate in the Mahayana "pantheon"

### Shambhala Hegemony related changes:
* Nerfed Inward Harmony option to have a lower chance of conversion if opted for the Hegemony formation, as religious homogeny is a part of the requirement to build up assertion and it would be too easy otherwise.
* Added flavourisation for the hegemony title.

### Others
* Grand Debauches can now also be held with treasury, piety or barter depending on government type/house power.
* Grand Debauches now have a five year cooldown, and will have the cooldown halved if culture has any parameter allowing more frequent feasts.
* Clamped down on travel entourage selection so that the game doesn't force random courtiers to join your "entourage" and therefore the grand debauch/orgy.
* Rearranged, reshuffled and removed some pre-set Expedition sites because there's quite a lot in Asia now.
* Special men-at-arms are now approximately 10% stronger than previously.
* Demonology schemes to summon a demon will now also take into account Intrigue for base success, as well as a lesser penalty against barons (none) and counts (-20 instead of -50)
* Transforming human women into succubi through sex as a futa succubus is now an opt-in, instead of automatic. (@Xiloscient)
* Aspasia is no longer a loose, independent landless noble family, but now properly one under the Byzantine Empire.
* Fixed a borked hidden effect in the Succubus Breastfeeding interaction.
* Succubi and Fox Spirits will not take the health malus from laying with the wayward succubus while travelling.
* Fixed tooltip for the Succubus Realms mapmode, and added a tooltip for if a county has a succubus on location but is not a leader (colored blue)
* Fixed Alter Self Milk option sometimes randomly taking away milk production instead.
* The Dominion of Lust will now be under a de jure hegemon if you are currently holding a Hegemon title.
* Buffed certain character templates.
* Buffed Brothel tier II and III gold income
* Made random-odds AI succubus conversion pulse slightly more common
* Reworded the whole "looted by horde" description in the Dominion demand submission war to be slightly more polite and nice.
* Event accusing a succubus ruler of harlotry should not fire for a revealed succubus, as their harlotry is already rather obvious.
* Suspicion events now have additional checks to prevent fellow succubi, witches, herbalists, Goetic demons and Autervelt-originated courtiers from being accuser in events accusing you of being a succubus.
* Introduce loc keys for Salmakis and Elegy of Hermaphroditus for the sake of localisation.
* Properly removed the buggy max domain slot effect.
* Fox Spirits can also use the Devaraja Ascension decision depending on number of tails attained.
* Adopted More Lifestyles' modified lifestyles panel to make clicking the new Fox Spirit lifestyle even possible.
* Miracle Births are now logged under both parents in a `succubus_birth_children` variable list to keep track of in code, as are Cambions in the `succubus_cambion_children`
* Bookmark character highlights are now half-size for size saving, and also added proper colored backgrounds for newer bookmark characters.
* (Debug) Debug decision to test succubus powers now set levels at a full 1000 for testing certain decisions that require that many
* All character interactions now use `is_available` instead of the depreciated `ai_potential`
* Certain tech debt considerations taken care of, partially due to the move to CK3 1.18
* Added (untranslated) localization for the Bloodlines part. My Gemini free credits ran out, sorry.

## Additional Attribution
* Gumiho illustration: [Dao Trong Le](https://www.artstation.com/artwork/KY45x)
* Gumiho illustration: [Shin-Ryeong by Fanfoxy](https://www.artstation.com/artwork/J9Zkwm)
* Kitsune illustration: [Kitsune by Art of Neight](https://www.artstation.com/artwork/186rNL)
* Tribal Kitsune illustration: [Dance With the Spirits by Kate Fox](https://www.deviantart.com/kate-fox/art/Dance-with-the-spirits-612342070)
* Kitsune Illustration: [Evil by shizen1102](https://www.deviantart.com/shizen1102/art/Evil-880112617)
* Shrine Path: [florent lebrun](https://www.artstation.com/artwork/J9Jzzz)
* Kitsune lifestyle: [Dark Temple of Zauris Forest by Andrea Fernandez Yuste](https://www.artstation.com/artwork/yDJLbR)
* Kitsune lifestyle icon: [Icon "Kitsune" by Yuliia Karkhut](https://www.artstation.com/artwork/8beqrx)
* Aspect of Desire icon: [Rati by Vijayakumar Arumugam](https://www.artstation.com/artwork/zAlgX6)
* [More Lifestyles](https://steamcommunity.com/workshop/filedetails/?id=3013259695)
* [Special thanks to Rascalov1337, creator of Tale of Nine Tails for CK2](https://www.loverslab.com/files/file/8277-ck2-tale-of-nine-tails/)
* Fox assets: [Princes of Darkness](https://steamcommunity.com/sharedfiles/filedetails/comments/2216659254)
* "Succubus Tail": [Warcraft: Guardians of Azeroth Reforged](https://steamcommunity.com/sharedfiles/filedetails/?id=2949767945)

# Update 0.17.1.3
## Tweaks
* Fixed a bugged trigger that prevents the adoption of Christian saints for pantheon.
* Reworking compatibility checks for Phaze's Futanari pregnancy *again* - now checks for the flag.
* Added missing piety icon group (and hence piety level descs) to Lilithist faiths
* Reduced requirement for Shambhala to 75% of region, and un-check Xia as it is now out of bounds of the original region.
* Fix certain pantheons unavailable to be adopted due to a scoping error.
* Reworked conditions re: vassals/powerful families in Dominion of Lust formation:
  * Administrative govts require three powerful family heads to be succubi and have high opinion, including current character
  * Mandala requires three tributaries of the same rank as you to be succubi and have high opinion
  * Other governments work as is.
* Renamed Saga (Norse) and Nemesis (Hellenic) deity keys due to conflicts with vanilla existing keys causing localisation bugs in non-English localisations.
* Overrode Carnalitas' Prostitution on_action to make it stop trying to stop you from whoring out after 45.
* Fixed *a slew* of issues with Gisele's Aspirations, particularly the Catholic conversion ones.
* Fixed a minor display issue with the succubus realms map mode
* Minor bug-fixes

# Update 0.17.1.2
## Tweaks
* Fixed a messed up errant `opinion_modifier` in the sense secrets interaction
* Redefined boundary of the Shambhala region

# Update 0.17.1.1
## Tweaks
* Added missing subheading localisation for bookmark characters as added in CK3 1.18
* Re-added the Lustborn Destiny 3 perk Succubi Sancta adding +1 Max Domain Limit through a slightly more complicated method but should allow only applicable government types to get the buff.
* Fixed typos causing certain Succubus Horn crafts to destroy at least one less horn during crafting
* Modified tributary interactions should no longer allow sex-related options unless both sides are adults.
* Compatibility checks for Phaze's Futanari pregnancy now checks for story cycle instead of trait for less erroring out.
* Minor bugfixes to slightly trim down error logs.
* Removed a duplicated Zoroastrian pantheon unlock scripted GUI.
* Defined a fallback for Milonga font for Japanese localisation
* Updated Simplified Chinese localisation (again) courtesy of TriBla on the Carnalitas Discord.

# Update 0.17.1
## Tweaks
* Account for Khadimist, Maromil and Madelenist holy sites in the Introduce Lilith to the Faith decision
* Visiting Lilithist holy site requirement for Introduce decision should hopefully count now if these locations are endpoints.
  * Pilgrimages specifically do not work regardless. This is an intentional restriction on Paradox's part that I could do nothing about.
* Form Dominion of Lust now also allows completion by having three Powerful Family heads that are succubus, including the player's house if applicable, to account for certain admin realms not having 'powerful vassals'.
* Enabled the previously-debug Lilithist locations shower in the Introduction decision.
* New gamerule to allow disabling Immaculate Conceptions/Miracle Births
* You can now use Immaculate Conceptions/Miracle Births on yourself.
* Check Succubus Stats decision now shows your "suspicion" as "Revealed" if you are a revealed succubus.
* The Escalating Tension counter will now be hidden once you are a revealed succubus.
* Un-inverted the responses for `cdol_major_decisions.0056`
* `cdol_revelation.0099` will now also be suppressed if one chooses to suppress succubus revelation events.
* Accounted for newly-added Asian regions for succubus adventurers
* Expedition rewards that gives prestige in lieu of Grace in the event of disabling the Autervelt will have proper description indicating that you in fact gained prestige instead.
* Being a Miracle Birth and being a Herbalist now also allows you to take the Awaken Succubus Ancestry decision. Cost is also slightly reduced if you have Mystic lifestyle or is a witch.
* Make sure so that you can't be "accused of harlotry" if you are already a revealed succubus.
* Event to increment Conqueress XP should no longer fire for male and secret succubus female characters.
* Ported over Carnalitas Arousal Framework's basic effect so that effects calling for the effect will not error out and bug out the rest of the suspicion file. CAF functions will not function without CAF actually installed however.
* Autervelt Punitive Expedition leaders should now vanish if they win the war, instead of awkwardly hanging around in Reykjavik doing nothing.
* Made AI mastery gain more common with suggestion from merrick1031 & merutina
* Removed certain triggers and loc keys that have been integrated into Carnalitas
* ~~Lustborn Destiny 3 perk Succubi Sancta will now also give +1 Min/Max Domain Limit~~
* Added a Sexual Mastery stat category to the Roll of Sistrens
* Succubus mapmode now also identifies locations where a succubus is present, but not a ruler.
* Taoists will now use Jiutian Xuannü as the "succubus patron"
* Disabled the Humours Resonance gamerule for good because none of you can be trusted.
* Renamed the Xuansu loc files so that DOL will not accidentally evaporate Dei's Xuansu locs
* Updated Simplified Chinese localization courtesy of 丁真耶格尔.
* Updated Spanish MTLed localization.

# Daughters of Lust 0.17
## Features
* Succubus Trait Track XP Gain:
  * Vanquisher/Conqueress: You now gain experience from killing enemy troops in battle and sieging holdings.
  ** On-reveal XP head start now also counts Empire titles (also worth 2 points) and non-completely controlled Kingdom titles (worth 1 point)
  * Matriarch: Gain XP from completing Befriend schemes as well as passively gaining through having many daughters.
  ** Creating Cambions and Miracle Births now give between 0-2 XP (previously 0-5 XP) due to other existing means of getting XP
  * Sorceress: Demonology schemes now give 2/4/6 XP instead of 2/5/8 XP; Mystical Transition will now give the same XP
  * Benefactress: (landed only) yearly income will also gain XP in this track, up to 1 XP at +1000 gold per annum.
  * Temptress: Successful seduce schemes now gives Temptress XP (except for certain special events, because PDX code jank reasons, sadly). XP gain from regular fornication randomised but generally reduced.
* [Pantheons] Added Kushite, Yoruba, Ancient Egyptian, Chinese and Japanese pantheons
  * Chinese pantheon names can change to display between romanised (default) names or Hanyu (chinese characters) names. Japanese too, and Norse can change from romanised and runic.
* [Expeditions] You can now toggle whether to receive notifications on new Expedition sites or not by right-clicking the Expeditions map mode button.
* [Expeditions] Game-start permanent expedition sites are now counted towards the counter on the map mode manifest. This does not impact total number of spawnable sites.
* [Expeditions] Expedition attempt cap per site increased from 3/4/5/7/10 to 3/5/7/9/12 (from Much Less to Much More, respectively)
* [Expeditions] Expeditions now have different 'Types' that decide what skill you have will affect rewards, risk chance, and certain multipliers on loot type depending on ruin type. You can toggle map mode to display specific types by right-clicking the button usually used for the site listing on Expedition Sites mapmode, or just hovering over those baronies.
* [Expeditions] Expeditions character interaction will no longer be blocked due to diplomatic range.
* [Expeditions] Added 25 new scripted permanent sites to account for the rest of Asia being added, and reshuffled a few old sites elsewhere.
* New Rare Artifact: *Fang of the Blind Dragon*.
* New Men-at-arms: 
  * Dragonewt, few but powerful elite dragonettes descending from a primoridal dragon, the blind steed of Lilith herself.
  * Alukah, succubus-like vampiric feminine figures with a certain bloodlust.
* New court position, *Autervelt Emissary*, serving as another means for passive Grace generation.
* New cultural tradition, *Lustful Initiations*, where members of culture get the Lustful trait on reaching adulthood, giving intrigue to Succubus trait and generally encourage more hedonism.
* Integrated Saltfish's Fake DLC Framework.	
* [DEFINES] Female attraction age now cuts off at 5000, like in Princes of Darkness.
* You can now toggle whether to see succubus expose/revelation events or not.
* You can now offer sex to increase tributary acceptance, and demand sex as tribute.
* By crossing certain milestones, you can achieve additional Devotion levels as a Mandala succubus ruler without having to go through the multi-generational gameplay intended.
* Added even more coat of arms for Lyskorie's Lewd Emblems
* [CDEI] Ported over decision to restore the Palace of the Five Kings

## Tweaks
* Unbroke the wayward harlot in `cdol_travel.0005`
* Passive succubus transformation and Aspirant generation should be slightly more common, provided the requirements are met. Requirements have also been slightly relaxed for both.
* Deirdre, Aspasia and Cleopatra now gained some basic resources as a "starter pack"
* New icon for Succubus Destiny track and new illustration for Lustborn Progeny track (refer to Additional Attribution)	
* [Expeditions] Rare Artifacts are now slightly more common. Reliquaries are now slightly less common.
* [Expeditions] Halved the odds of site discovery events because even at current rates it still happen too often.
* [Expeditions] Terraced Hills terrain now acounted for.
* [Reliquaries] Rare Artifacts are now slightly more common.
* [Reliquaries] Reliquaries now have a spark feature at 200 boxes per Grand Prize.
* [Pantheons] Right-side deity display rewritten to be more modular and less unwieldy code-wise. 
* [Pantheons] Unless your faith has the Aniconist tenet, you will be able to see the Pantheons button and panel. Specific pantheon adoption/use restrictions still apply.
* [Pantheons] Icons in Pantheon screen slightly enlarged.
* [Pantheons] Side stripes on pantheon now uses solid color .dds textures because the game is pissed if you use too many `tintcolor`s
* [Pantheons] All +5% Fertility pantheon blessings are now +10%
* [Pantheons] All Direct Vassal Opinion blessings are now +8, up from +5
* [Pantheons] Hinduism deities now actually have an icon, because a certain dumbass (me) wrote `hindu_positive` instead of `hinduism_positive`
* [Pantheons] Removing a deity/figure from Judaism collection onwards will now actually remove the associated modifier.
* [Pantheons] Added Mark and Luke to the Christianity veneration because I somehow forgot about half the Gospel writers.
* [Pantheons] The Expeditions mapmode button is moved slightly to get out of the way of the Meritocratic/Celestial GUI
* Added `DeathDeityHerHim` to Lilithist faiths.
* Losing a battle now properly disqualify you from the Unkillable Demon Queen epithet.
* Event now properly fires if a succubus wins the Dominion rebellion war. Founding the Dominion of Lust will now also account for AUH-added government types when checking crown authority laws.
   **(0.17.0.1)** Un-borked the reliquary decision and replaced the icon links.	
   **(0.17.0.2)** Fixed some broken localization keys and fixed the Matriarch track description mistakenly refering to the Conqueress track instead
   **(0.17.0.2)** Updated Korean localization by 0Rino0 
   **(0.17.0.3)** Re-asserted mastery limits for Induce Mystical Transition scheme
   **(0.17.0.3)** Properly make sure the toggle for revealed succubus event suppression works.
   **(0.17.0.3)** Fixed Cangjie's pantheon effect having a negative effect instead of positive.
   **(0.17.0.3)** Deirdre events now use `?=` to check for the path variable to prevent erroring out if the AI chose not to pursue a path.
   **(0.17.0.3)** Autervelt Emissary no longer available if the Autervelt is disabled on game rule.

## Additional Attribution
* New Lustborn Progeny track illustration: Enlightenment of Lilithian by shizen1102](https://www.deviantart.com/shizen1102/art/Enlightenment-of-Lilithian-606265633)
* Dragonewt illustration from @nekoemonn](https://x.com/nekoemonn/status/1947290077387723196)
* Alukah illustration from Joe Peralta](https://www.artstation.com/artwork/m5yXZ)
* Devaraja Ascendancy from sandara](https://www.deviantart.com/sandara/art/Black-Angel-464724631)

# Update 0.16.1
## Tweaks
* Adopting lowborn/obscure house succubi will now allow you to choose between three different options: adopter first name + adoptee original house (default), adopter + adoptee's houses, or straight adoption into adopter's house
  * This also fixes actually grabbing the adoptee's original house's name, which wasn't working before.
* Decision to introduce Lilith into the faith now also viable if your head of faith is a succubus, in lieu of requiring a strong hook.
* Minor changes to the `carn_sex_scene_effect_v2` effect that allows suppression of events, allowing for a cleaner and less interruptive experience during orgies.
  * The corresponding update will be part of Carnalitas in the next update (circa November, whenever All Under Heaven drops) - for now, the change has been included in DOL to make sure these rewrites work as intended.
* The expedition sites map mode button now actually gets out of the way if you open up the county view.
* Carnalitas' original prostitution decision now only has very nominal restrictions if you are a succubus, and does not require you to be below 45 anymore. (overrides the original decision in Carnalitas)
* Added missing Coronations DLC annointment doctrines into extant religion familes. 
* Blodeuwedd pantheon bonus now gives medium hostile scheme phase duration bonus, instead of minor (a la Circe)
* Pantheon bonuses that added light and heavy cavalry bonuses now also includes archer cavalry
* Added a few more Lilith-adjacent pantheon options into the Special section
* The modifier preview in the big selected pantheons button in the Pantheon window actually wraps, so that excessively long effect names actually get a newline instead of awkwardly stretching into another box's place.
* Right-hand panel deity selection buttons now have slightly smaller text to accomodate a third row of modifiers (such as in the case of the cavalry-related ones)
* Give the 'Lustborne' colour (pink-ish shade used in the Lustborne 'pantheon') its own named format.
* Slightly rewrote the Immaculate Conception mechanism so that it would hopefully be more consistent in killing off the surrogate mother instead of leaving weird stragglers around.
  * Your child may accidentally become Bosnian, however.
  * Also reordered naming so that the option to leave the magical baby to your lover actually referred to your lover in the option.
  * Added 16 extra possible Autervelt regent names for zero particular reason.
* Not officially supported but there's a file in `common/scripted_modifiers` that changed marriage acceptance modifier to ignore age if you're a succubus. Also includes modifiers from Phaze's Futanari Mod, since you're meant to place DOL after PFM in the load order anyway, and there's overlap between the two. Of course, this will mess with total conversion, which near-universally also edits this modifier
  * File is appended with a .bak extension. If you want to use it, rename and remove the .bak extension.

# Daughters of Lust 0.16
## Features 
   **New scheme:** Induce Mystical Transition: Unlocked at 200 levels of Mastery, a powerful succubus can channel a great amount of Sexual Power to convert a male character into a woman.
   **Epidemics:** Four new epidemics that may increase (or decrease) your breasts and dick sizes. 
  * Every month, there's a random chance of you getting cured or getting increased effects from the epidemic(s). Chance of cure is increased by employing a Personal Physician
* Integrated 684 lustmark CoA emblems to the Lewd CoAs collection, originally from Lyskorie's Lewd Emblems.
  * Succubus dynamically spawned realms (such as adventurers or punitive Autervelt expeditions) will now also use these.
* Integrated the num-to-string caster function from "Historical Bloodlines - Founder's Portrait GUI Edit"
* Custom description given to the Carnalitas lactation change effect, which will now properly display as "milk production increases/decreases by $VALUE$." 
  * This has been integrated into Carnalitas proper!
* Expanded range of succubus dairy products that can be made: yogurt, kumis (Turkic fermented mare's milk) and sushan (early Chinese ice cream) are now available.
~~* New bookmark character: **Lady Libuše**, co-founder of the Přemyslid dynasty. **No bespoke content yet, but will be soon.**~~### Axed.

## Tweaks
* Expanded requirements for special DOL-specific agent roles to also allow demon-possessed characters.
* Slight adjustment to make the Cambion Witch actually your culture/religion.
* Reduced cooldown for making succubus dairy product (previously only cheese) from 100 to 60 months
* Corrected Vohu Manah blessing modifier to work properly
* Remove a duplicate of `cdol_start_scenario.1253`
* AI will no longer choose to break Autervelt tributary if they are not an independent ruler.

# Update 0.15.2

## Tweaks
* Added trait level tracks icon for the two Auterveltin Arts subbranches
* Re-compressed the Auterveltin Blood icon.
* Removed the scrapped Mahavidya from being checked by Pantheon effects

# Update 0.15.1

## Features
* Add 44 new lustmark CoA emblems to the Lewd CoAs collection, based on womb tattoo designs curated from the development of Lyskorie's Lustmarks

## Tweaks
* Removed the vanilla gamerule requirement for the Dominion of Lust decision
* Added missing localisation for pantheon adoption requirements for new "pantheons" added in 0.15
* Marked the option of opting out of Gisele Karling's story content as "dangerous"
* Removed one single excess opening square bracket somewhere in the Zoroastrian yazata localisation text.

# Daughters of Lust 0.15

## Features
* **Bloodlines**: Introducing four "bloodlines" - inheritable traits that you (and your children) can inherit.
  * **Divine Blood of Lilith:**
  * **Blood of the Sovereign of Lust:**
  * **Children of Helen:**
  * **Royal Line of Sheba:**
  ** *Full compatibility with Historical Bloodlines/历史血脉GUI is included - if this mod is installed, these "traits" will show up as bloodlines like all other bloodlines in that mod.*
* **New Faiths:**: Introducing three new faiths - offshoots of Abrahamic religions, but so heretical they may as well be considered their own.
  * **al-Khadimiyya**:
  * **Madeleinist**: Originally introduced in Carnalitas Dei,
  * **Maromilist** (or *Plotskoslavije*, *Sarkikodox*): 
  * The two new faux-Christian faiths can Mend the Schism.
* New travel event in the same vein as Helen of Troy, but for South Arabia.
   **New Pantheons:** Several new "pantheons" are added - in quote marks, as calling these "pantheons" are not strictly accurate:
  * **Christianity**:
  * **Judaism**:
  * **Zoroastrianism**:
  * **Jainism**:
  * **Buddhism**:
* Gisele Karling now actually is part of the 867 DOL bookmark.
* You can now toggle between whether cambions should randomly carry a negative genetic trait or not.
* Certain Lilithist faiths can now occasionally flare up as Christian heresies.
* A short event chain allowing you to play as Arwa al-Sulayhi in the 1066 bookmark is now available.
* Learning above 8 will decrease cost to become succubus, up to a certain amount.

## Tweaks
* The Lilithist faith has been split into two different religions belonging to different religious families - Abrahamic and Pagan
  * I actually haven't had in mind what to do with Lilityadharma. A third religion for Eastern faiths, maybe?
* The good succubus doctrine has unique names for al-Khadimiyya and Christian faiths (including Madeleinist and Maromilist)
* You will no longer gain suspicion on using sexual power etc. if you're already a revealed succubus.
* You can now rediscover Creitem Leannan holy sites if you have reformed the faith.
* Helen of Troy travel event now restricts you by faith/culture
* Mentions of "Pantheon" now will read as "Venerated/Veneration" and "Deity" with "figures" if you are monotheistic for the "Pantheon"
* Greatly reduced the upkeep price of pantheon deities by 70%. Monthly prestige mult deity blessings now give +7,5% instead of +5%
* [Autervelt] Autervelt interactions now actually disabled if you disable the Autervelt, which should stop the AI from doing Autervelt shit through the interactions.
* Mangled angel wings mesh should be fixed. Thank you to Magnus from Legacy of the Gods and Sparc from the PoD team for providing me with the files from PoD's dev build.
  * Other wings still kind of mangled though. Sorry.
* Serpentine should now have Male Adultery criminalised instead of Female Adultery
* Serpentine now has Athens as a holy site.

## Additional Attribution
* Children of Helen icon from Swan from the Noun Project
* Sheba Heritage icon from Wikipedia: seal of Kingdom of Sheba

# Update 0.14.3

## Features
* New translation localization for every non-English language, courtesy of Google Gemini, dodgy Python code and over a week of manual revision.
  * Simplified Chinese translation by CyberOgas [https://www.loverslab.com/profile/9856974-cyberogas/] included - I translated untranslated localization keys as well as 0.14.3-added keys with Gemini, but prior work is left as is.
  * Should be about 80-90% functional. Things to look out for: occasional English word slipping through, occasional formatting breaks (because Gemini likes to flippantly swallow formatting markings for unknown reasons.)
  * **Untranslated:** Pantheon tooltips are left untranslated from English due to concerns with Gemini API pricing, rate limit and token count.
* New font for Cyrillic displays for the Milonga formatting - using Kyiv Region Typeface by White Studio Design and Dmytro Rastvortsev

## Tweaks
* Checks to make sure the Dominion of Lust actually exists before checking whether a character is its holder, otherwise invalidate the *Demand Submission* interaction entirely.
* Proper desc for the Personal Deity for Hermaphrodite faith
* Decision to introduce acceptance to witchcraft now uses DOL's custom description
* Replacing every `any_secret = { secret_type = cdol_secret_succubus }` with a custom tooltip to aid readability
* A few minor bugfixes in scripted effects
* Changed a triggered opinion in the `cdol_succubus` trait which doesn't work at all - now having a culture with a succubus acceptance parameter grants +10 general opinion
* Remove excess closing bracket in the scripted effect to found the Oponskoye Kingdom.
* Rewrote the flag effect in `cdol_combat_event.0201` to actually add a flag, instead of the invalid `name`

# Update 0.14.2 

## Tweaks

   Fixed the **Grand Debauch** (aka orgy) Activity from not firing events due to a mangled bit of code. The standalone Grand Debauch mod is fine, however.
* Slight rewrite to the pregnancy outcome for Miracle Births - males will not get the succubus ancestry flag
* Edited localization `cdol_pregnancy_0004_child_has_succubus_ancestry` to get name of carn_sex_partner instead of "recipient", which will draw errors if triggered via event instead of interaction.

# Update 0.14.1

## Tweaks

   New DOL gamerule categories: **Compatibility** (see below), **Autervelt**, and **Expeditions**.
* New gamerules to manage certain compatibility overrides and additions depending on whether Medieval Matriarchs and/or Sappho's Daughter II is enabled. *(experimental)*
* Rewrite of the gender laws override that apparently fixed the gender law being forced into Male Only when gaining a new title while not having Male Only succession law.
* Tooltip for Female Only failure condition now actually mentions the three dynasty modifiers in MM/SD2/DOL, instead of just the MM one.
   **[Expeditions]** Succubi will now no longer become ill or Dustplagued as part of Expedition Risk outcomes.
   **[Expeditions]** Every Expedition advance is now more likely to gain an outcome as odds for empty outcome is reduced and dispersed elsewhere.
* GUI element for *Ask for Artifact* modified to accurately require 500 Grace to be enabled, instead of 2000. 

# Daughters of Lust 0.14

## Features
   **Reliquary:** The best worst mechanic from Stellaris is back. I am very very sorry but something has to feed my gacha gambling addiction.
  * You can purchase **Reliquaries** with Gold, Prestige, Piety or Grace, but the price is quite expensive.
  * You have a low chance of getting a Unique Artifact, as well as chance for other rewards like gold, prestige, piety, renown, or low-quality artifacts.
   **Expeditions:** Go on expeditions around the world on Expedition Sites, and discover Reliquaries and great rewards.
  * Manage two meters of **Risk** and **Moves** to make the most out of your Expeditions without overly injuring yourself.
  * Number of moves as well as baseline Risk is governed by many factors, such as terrain, weather, culture era, certain traits, and more.
  * Chance for resources, artifacts, Reliquaries and even Unique Artifacts.
  * Travel to one using a character interaction to any ruler whose realm contains an Expedition Site, which can be viewed with the new Expedition Sites mapmode.
  * For a more in-depth explanation, check out **Expeditions**, **Expedition Moves** and **Expedition Risk** Game Concepts in the Encyclopedia. it's a ridiculously convoluted system that I can't explain in a changelog.
* Added a litany of unique, as well as not-unique artifacts that can be gained either through opening Reliquaries or conducting Expeditions.
   **Disguise and Depart:** If you are too old (or your Suspicion is too high), you can choose to abdicate and become an Adventurer, resetting your Suspicion (if applicable) and set your "false" age to 18-21. If you are a secret succubus and you are exposed, your age will return to your real age! (Thank you Seeker88 on LL for the idea!)
   **Dominion of Lust:** A difficult, very much endgame formable, which can be formed if you are Duchy tier or above. On formation, if you fail to have a supermajority of your counties either follow a faith or is a culture that accept succubi, or held by a succubus, vassals disagreeing with succubus dominion will rise up to dismantle the Dominion of Lust. Great rewards await if you prevail victorious, but the consequences are grave if you fail to put down human resistance.
* **[Autervelt]**: Added two new Spending Grace interactions:
  * *Request Lustborne Artifact:* For 500 Grace, you can get a random low rarity Lustborne artifact (common-masterwork). Obviously, you can't use these for Gift Artifact to launder Grace.
  * *Request Auterveltin Heir:* For 4000 Grace, you can request to have sex with the current Regent and bear a child with Auterveltin blood, which will be named your designated heir when they are born. Each child born through this interaction grants +1 Grace to their parent as long as they are alive.
   **New Playable:** So remember that nun daughter of Louis II with like six personality traits? Yeah you can play as her now.

## Tweaks
* Customizable localization now displays 'Succubus', 'Lilith', etc. if you play with the Total Conversion gamerule.
* Ported the futa marriages trigger from Phaze's Futa Mod properly so that the scripted trigger don't accidentally error out into true again. 
   **[Autervelt]** Send Artifact now actually checks so that you can't send Lustborne artifacts
* Fixed the "secret" succubus part of the `cdol_is_succubus_trigger` with a custom tooltip because Paradox in their great wisdom for some fucking reason included a SECRET to pull the secret name in the localization that the `any_secret` trigger does not actually use
* Added fallback for Russian language localization for Milonga formatting
* Temperaments now disabled by default due to performance concerns.
* Horn Power no longer is marked with a "unique" golden trim as an icon because you can get that shit everywhere nowadays.
   Fixed a broken trigger in the **Introduce Lilith to the Faith** decision that always ticked as valid.
   **Introduce Lilith to the Faith** conditions if HoF exists now requires both **100** (previously 80) opinion *and* a Hook.
   **Introduce Lilith to the Faith** now requires maximum Piety level instead of a level before maximum, as well as requiring **6000** (previously 5000) and costing **3000** (previously 2000) Piety
   **Seal Womb** now applies a character modifier to tank your fertility, in case the Carnalitas flag fails.
   **Succubus Destiny** legacy: *Empowered, Emboldened* now retroactively gives every female member a commander modifier upon taking the perk, as well as removing the condition requiring newly-adult female members of the dynasty to be a succubus. Dynast still has to be a succubus.

## Additional Attribution
* Auterveltin Heart graphic: Demon Heart by Ben Hosac [https://bhosac.artstation.com/projects/oA2km]
* Arc-en-Ciel / Nordljoss: Pride and Prejudice by Mukhlis Nur [https://www.artstation.com/artwork/VgLVxN]
* Venom of the First Serpent: Serpent Venom Vial by Jacqueline Manherz [https://www.artstation.com/artwork/XJBv53]
* Crown of the Lilith of the South: some Hellenistic diadem on Wikipedia - you'd be surprised to learn how hard antiquity Arabian headwear is to find.
* Panoplia: Eastern Scale Linothorax by Richer de Persis [https://www.artstation.com/artwork/8bAyBQ]
* Medallion: Medallion with Eye by Catherine Mosyakova [https://www.artstation.com/artwork/8eezox]
* Diamond: Replica of the Koh-i-Noor on Wikipedia Commons [https://commons.wikimedia.org/wiki/File:Replica_of_the_Koh-i-Noor.jpg]

# Daughters of Lust (and Love? Legend?) 0.13

## Features
* **Updated for CKIII 1.16.\***
   **Autervelt:** Ever miss CK2 China? No longer! **Autervelt**, Daughters of Lust's second module, allows succubi to interact with a parallel world, the Autervelt, and accumulate or spend Grace in exchange for favours.
  * For specific details, consult `autervelt_notes.md` for more detailed information. There's a lot of things going on that I would struggle to put into a changelog.
* A new commander trait, **Auterveltin Arts**, for Autervelt origin strategists. Due to its nature as a commander trait, female succubi may randomly gain it as well. Ability to learn this trait from courtiers with the trait will come in a future update.
   **Cultural Traditions:** Added a cultural tradition, Homogamy, that allows same-sex marriage.
  * *Vanilla Override:* Scripted trigger `allowed_to_marry_same_sex_trigger` is overridden. Includes everything from Phaze's Futa Mod, Medieval Matriarchs, Sappho's Daughter II and After the End.
  * Homogamy is available as a standalone download.
  * Additionally, two other traditions that buff succubi: Warriors of Lust and Succubus Acceptance
* Decision to proclaim a succubus dynasty. Similar to Medieval Matriachs, but with succubi.
  * *Vanilla Override:* Scripted trigger `succession_gender_laws` is overridden, as well as several triggers related to marriage laws. Merged Medieval Matriarchs, Sappho's Daughter II and Daughters of Lust's own implementation. **Modifiers and triggers from Medieval Matriarchs and Sappho's Daughter are also included, though hopefully should not show up in regular gameplay.**
* Two new formables! As Kingdom-tier formables, they are similar in condition to the Shadow Isles formable.
  * **Garden of the Hesperides**: Centered in Lixus, Gharb, Morocco, inspired by the Garden of the Hesperides in Greek mythology.
  * **Oponskoye Kingdom:** Inspired by the idea of Opona / Land of Chud / Land of White Water in Russian imagination as a utopia.
* Added a combat event.
* New "playable" character: An esoteric cult of the unity of sexes found itself breathing one last gasp, as a wandering oracle escaped its destruction, setting out to revive the faith she grew up under. She doesn't have a bookmark yet. Just play as vaguely anyone near the Mediterranean and you'll get a popup in a day or two.
* New events: 
  * `cdol_suspicion.1021`: A female ruler around you is suspected to be a succubus, and your particualrly zealous ass is motivated to call her out.
  * `cdol_suspicion.2620`: You have a pox, and the weird powder in your inventory may just be able to cure it?
* Four Temperaments: Sanguine, Choleric, Melancholic and Phlegmatic. Inspired by Princes of Darkness as well as outdated humours theory, characters will have their temperament decided at game start (or when they turn adult), and seeded quarterly if not already having one. Sexual power gain is increased by 20% when having sex with a partner of the same Temperament, while actions with said same temperament partner are 20% cheaper.

## Tweaks
* Replaces the theme and added content source to `cdol_combat_event` events.
* The Garden of Eden foundation decision is now also valid if you have introduced a doctrine that made succubus trait a virtue, as well as having a unique name if founded by an Islam religion character.
* Corrected some bracketing bullshit in the Pantheon GUI window
* An alert has been added when you have an active Aspiration as any of the bookmark characters so that you can keep track of the Aspiration goals without having to open the character window.
* Fixed Wild Huntresses not gaining era-specific Leyline innovation buffs.
* Rewrote bookmark adventurers spawn as 1.16 changes to domiciles caused certain issues with the previous method.
* Added specific parameters to the succubus relations religious doctrines to support parameter detection.
* Slight tweak to the Succubus trait proper.
* Added weights for `cdol_adventurers.0008` so that succubi are less likely to betray an adventurer.
* You can now gain/lose weight with Alter Self
* Fixed illustrations for the special option in Grand Debauch not showing up.
* Rewrote the damn script values that calculate sexual power gain and limit again.
* Immaculate Conceptions will not happen if the mother is a succubus that has sealed womb.
* Children of Hermaphroditus faith now has Spiritual HoF doctrine since Temporal wouldn't have worked regardless with the Theocratic clergy.
* (0.13.1) Limit Outerworld interactions to AI succubi of Duchy-tier or higher to lighten calculation loads. Counts are irrelevant.
* (0.13.1) Rewrote the event for accumulating phase progress per month by wiring an actual recursive loop as originally intended.

## Additional Attribution
* Hesperides: Garden of Hesperides by Albert Herter
* Oponskoye: Pilgrim and the Radiant City by Nicholas Roerich
* Establish Lustborne Dynasty illust: 练习 (Practice) by 2016may (13038148) [https://www.pixiv.net/en/artworks/60548478]
* Herma of Aphroditus/Hermaphroditus: sourced from [Aphroditus] on Wikipedia

# Daughters of Lust 0.12

## Features
   **Dynasty Legacies:** Added two new dynasty legacies: Lustborn Progeny and Lustborn Destiy
  * **Lustborn Progeny:** Focuses on the home, and your own dynasty.
  * **Lustborn Destiny:** Focuses on conquest and furthering succubus influence by force.
* **Men (Women?)-at-Arms!**: Five new MaA units recruitable after picking the first two Lustborn Destiny perks!
* New Lilithist faith: Cult of Hermaphroditus, for hermaphrodite succubi. There is content tied, but due to time constraints I can't implement it yet.
* You can proclaim yourself equal to Lilith if you're enough of a baddie
  * Note: This religion change will only be visible from the perspective of a character following that very religion. Catholics for example will only see 'Lilith', not 'Lilith Matilda' or whatever your female character name is.
* Fancy new sidebar to show sexual power at a glance, like an actual mana bar
* Widgets to show lactation and fetishes independent of the character window, just in case players play with some other mod that overrides the Carnalitas-modified character window.
* Newfangled achievements button and window that was totally not stolen from Princes of Darkness.
* Revamped Succubus Realms mapmode button, as well as a new button that lists all succubi in the world.
* Newfangled Pantheon button and window, detached from the decision view. This also means the old Pantheon decision is sunsetted. Also added Norse pantheon. And Slavic pantheon.
* Added two new achievements.

## Tweaks
* Made sure `cdol_travel.0003` only fires if a specific pool character is found instead of just firing with an errored event.
   **Alter Self** can now remove Infirm.
* Made succubi *way* less likely to reveal themselves if liege or surrounding rulers are anti-witchcraft
* Special doctrines to make succubi virtuous (or sinful) has been moved from Special category to Main category because some nonsense in the backend cause the thing to bug out and not actually properly create virtues if you reform or create new faith from a faith that previously has one.
* Makes being converted to succubus by sex with a futanari succubus slightly more common.
* Fixed title and desc for `cdol_suspicion.2501`, the receiver counterpart to the lock of hair artifact event, which previously used `cdol_suspicion.2500`, the giver counterpart instead.
* Moved the debug decision into the debug category.
* Moved the debug Immaculate Conception interaction to the debug section (and make it so that you can't target yourself)
* Moved the succubus realms mapmode button a bit to the right
* Edited the succubus realms mapmode button so that it works both as an on and off switch, and not have to awkwardly click "go back to Realms mode"
* Added `_old` loc variants to Umayism and Leananic, so that you don't just get code if you reform either.
* Added Milonga font for fancy schmancy display, allowed under Open Font License 1.1.
* Fixed base chance modifiers for AI to do the reveal decision.
* Fixed the damn tooltip of the check succubus stats decision to actually show the number of revealed succubi because scoping and datatypes is a dark arts Paradox refused to elaborate ever since its discovery during the Great Northern War.
* Fixed a bugged nickname to allow it to show up once you reveal yourself as a succubus.
* Added a missing localization key for the generic version of Cambion as a game concept.
* Clarified the holy site visitation condition for the decision to introduce Lilith to the faith - will now say `travelled through` instead of `visited`
* Fixed some misspelt keys for two Holy Order names for Leannanic which caused the name to not render properly.
* A lot of localization key tweaks. Search by "0.12" throughout the entire localization folder to find what changed. I'm so sorry for translators.
* Removed some duplicate localization entries
   **Leannán Tuatha** is now called **Creitem Lennán** - "Leannán (sídhe) Faith" - for more authentic Old/Middle Irish naming, as well as making more sense within the context of an obscure Celtic worship tradition regarding a specific type of sídhe.
* Properly scoped the no religious head condition to faith in the Adopt Lilith into Religion decision
* Re-named the key for Carnalitas Dei's Babylonia holy site so that it won't override vanilla's own Babylonia holy site.
* Fixed the logic of checking for Head of Faith for the Introduce Lilith to the Faith decision
* Moved the Cnoc Uisnigh holy site location from the barony of Birr to the barony of Uisneach, where Cnoc Uisnigh is literally named after.
* Tossed a few vanilla nicknames into the random effect that gives you a nickname once you become a succubus and retweaked weights.
* Adopt Foreign Pantheon now requires one level of Piety less if you are a Theologian

## Additional Attribution
* Lesser Lilim: Will o' the Wisp by Samuel Allan [https://samuelallan.artstation.com/projects/8w5k1w]
* Greater Lilim: Smite x MTG Liliana Vess by Jordan Kerbow [https://www.artstation.com/artwork/3qAJ4m] (partial)
* Ardat-Lili: Purple by Veli Nyström [https://www.artstation.com/artwork/wNDNX]
* Wild Huntress: Female hunter by Song Nan Li [https://www.artstation.com/artwork/gLb3K]
* Common Yakshi: Yakshini Fanart by Zi Mo [https://www.artstation.com/artwork/kDoLY0]
* Lustborn Progeny/Destiny: Pale Sister by Anato Finnstark [https://www.artstation.com/artwork/RYOkAm]

# Daughters of Lust 0.11.2

## Features
* Added optional objectives for Deirdre's Proselytise and Bard aspiration.
* Added additional aspiration for Deirdre to kick the non-Celts out of Britannia (or Francia) after completing respective conquest aspirations.
* Added the rest of the Skyrim LewdMarks collection as coat of arms (77-96)

## Tweaks
* Bookmark characters should have enough excess health to stay above 5.0 and not get hit with the Infirm event on start. Since Deirdre has lower health innately due to her faith, it is still recommended that you spec the medicine lifestyle and grab some health boosts.
* Deirdre is now Temperate, Lustful and Eccentric
* Aspasia is now Cynical, Lustful and Gregarious
* Reordering a few things in the reward events so that the rewards are given *before* an option is selected. Nothing fundamentally changed.
* Provinces converted to Leananist (or whatever religion Deirdre is following at the time) will gain a short-term temporary modifier to make it harder to convert so that Willy the Conqueror doesn't keep re-converting it.
* Deirdre's Bard interaction should properly grant more progress towards completion if regalling King/Emperor-tier rulers, rather than just for the last option.
* Deirdre's Bard interaction now has a 5-year cooldown for each recipient to prevent same-ruler cheesing.
* Actually ensure the bookmark characters don't have a random focus set for them, which happened for some damn reason.
* Fixed an error in an event where it looks for the "focus" Chaste.
* Remove references to old Dominatio "lasciviousness" modifier, which does not exist here
* Refined tooltips for optional objectives, so that the reason for reward and the reward itself is in the same line.

## Localization
* New and changed localization keys are marked between comments of # --- 0.11.2 ADDITIONS/CHANGES and # --- END OF ADDITIONS/CHANGES. If providing translation, please make sure to copy these over and replace the respective pre-0.11.2 keys with the new updated localization.

# Daughters of Lust 0.11.1

## Features
* Add a special duchy capital building, with a tie-in decision. I won't spoil the surprise - check it out for yourself.

## Tweaks
* Optimized under-the-hood title assignment codes for bookmark characters. Cleopatra should actually be administrative if Egypt is administrative. Aspasia will now be a landless adventurer if Athens' top liege is not Administrative (*cough* PoD *cough*)
* If playing with Princes of Darkness, bookmark characters will now go through a vampire customization if not selected by the player. If player elects to switch afterwards, they'll still be able to re-customize through PoD's designer.
  * *Note:* Because of how PoD customization works, all bookmark character religions will be changed to that of a PoD-appropriate faith. As for now, if you want to play them with CDOL faiths (which is the way it was intended for Deirdre at least) you most likely will have to console your faith back in.

## Happy Lunar New Year, lads.

# Daughters of Lust 0.11

## Features
* Ported the two Lilithist religions from Carnalitas Dei, as well as adding five new ones - the Cult of Eosphoros, the Serpentines, the Lilityadharma, the Umayist Tengri and the Leannán Tuatha.
  * **LOAD AFTER CARNALITAS DEI/CARNALITAS DEI DETENETIZED AND ANY TOTAL CONVERSIONS.**
  * Customizable localization has been changed accordingly to map to these faiths.
  * Some of the new faiths have hidden holy sites that can be activated when fulfilling certain requirements.
  * Leannán Tuatha, Insular Christianity and other Goidelic/Brythonic characters with an unreformed faith have a unique (for now) Pantheon system where you can choose four Deities at any one time. Starting with Gaelic gods, one can unlock Brythonic, Gallic, Treverian and Celtiberian Celtic deities by expanding and unlocking holy sites (for Leannan Tuatha). 
  * For obvious reasons, these religions may not work in their entirety in a TC, and holy sites will not be present.
* A mighty succubus with a firm enough grip in the region theorized to be the Garden of Eden may actually restore the Garden of Eden.
  * Req: Lilithist faith: anything not Lilityadharma (go do Shambhala) or Umayism
* A mighty succubus with a firm enough grip in Tibet can proclaim Shambhala assuming they fulfill religion requirements.
  * Req: Lilithist faith: Lilityadharma 
* There's also a certain kingdom in the middle of the British Isles that you can form by owning a bunch of small islands. Not saying what though - it's a secret.
* New special structures: Hanging Gardens, Tree of Knowledge, etc.
  * The Hanging Gardens can be found in the barony of al-Hila, where Babylon is. There is also a minor decision tied to this barony
  * The Tree of Knowledge must first be built by the ruler of Eden, before others can obtain seeds and branches to build their own, inferior versions. The Tree of Knowledge will provide minor buffs for the province it is on and provide occasional annual harvests of the Fruit of Knowledge, which, like the succubus breast milk cheese, can be consumed, among other things
* **Grand Debauch**, aka Orgy: You can now host an orgy!
  * Comes in two variants: *regular* and *masked*, made possible by content from Carnalitas Dominatio and Intimate Encounters specifically.
   **Bookmark Characters:** *Daughters of Lust* now comes with three bookmark characters - characters from history or mythology that has been turned into succubi (or the regional equivalents) - not necessarily for lust reasons, but more as a second go at life, in a way. With the Aspiration systems, these three characters all have short- and medium-term goals with great rewards that can be worked towards.
  * Deirdre "of the Sorrows" - Oriel (Ireland), landless adventurer.
  * Aspasia - Boeotia (Hellas), landless administrative.
  * Cleopatra VII "Thea Philopator" - Alexandria (Egypt), landless adventurer (or administrative, if Egypt is set to always be administrative.)
  * Without *Roads to Power*, all characters will replace the ruler of the county they're supposed to be in if selected, and be a courtier if not.
  * **IMPORTANT:** With mods like Rajas of Asia, More Bookmarks+, etc. and total conversions (TCs) that use the base CK3 map such as Princes of Darkness or The Fallen Eagle, use the "Vanilla/Earthlike" setting in the world setting gamerule. Otherwise, use the "Total Conversion" gamerule, which will disable content that references real-world Earth for more stability (to a certain degree).

## Tweaks
* The previous Eat Cheese and Consume Dust has been combined into one master-decision to consume mystical produce in general.
* The Dustplague XP track deterioration should work properly now, and has been tweaked again to drop by 0.8 a month.

## Incompatibilites
* **A Game of Thrones**: Previously compatible - nature of change caused unknown errors that led to crash.

## Additional Attribution
* The Tree of Life by Jonathan Joel Chiu [https://www.artstation.com/artwork/EawPd2]
* Dao by Athul Thottappilly [https://www.artstation.com/artwork/v1P6Vv]
* Grand Debauch Regular: Orge di Messalina by Federico Faruffini; Masked: Masked Ball - Konstantin Andreevic Somov
* Assorted pantheon decision headers:
  * Memento Mori by Mikael Javaid-Camua [https://www.artstation.com/artwork/W2qW6N]
  * The Sisters of Danu by Vin Hill [https://www.artstation.com/artwork/4bzJYq]
  * Ullr Runestone by Aethelwulf Art [https://www.artstation.com/artwork/OmPv9k]
  * Cernunnos and his Druids by Raphael Lacoste [https://www.artstation.com/artwork/RZgGv]
* Skye decision illustration: Journey in the Skye Land by Raphael Lacoste [https://www.artstation.com/artwork/qJWeD]

# Daughters of Lust 0.10.5

## Tweaks
* General adjustment of the stat initialisation event so that it doesn't fuck over players.
* Made passive succubus transformation slightly less common
* Nerfed the ridiculous amount of knight effectiveness on the vanquisher track by 66%. 500% at max is still a lot.
* No longer overrides nickname with a succubus-related one on revelation if you currently have a good nickname, for all the Stupor Mundi enjoyers.
* Removed a loose file from previous cut content.
* General syntax fixes to make the mod (hopefully) more stable.
* Dust affliction monthly rate changed to -1, from previously -0.5. That said it apparently does nothing. Thanks PDX.

# Daughters of Lust 0.10

## Features
* Added **wings**, courtesy of *Princes of Darkness* (public domain license).
  * If using CBO, load CBO *after* CDOL - god knwos why but the wings cause crash if loaded before CDOL
  * If using POD, wings from POD will override these (if applicable)
* Added **new artifacts**: Ranging from hairs, cheese, horns, horn-derived byproducts and more. Owning one of them as a non-succubus may have side effects, however.
* Added an illness non-succubi may contract if they sniff too much horn-ground powder.
* Random titled female rulers as well as spouses of duchy+ male rulers can now be randomly seeded to gain succubus ancestry or outright turn into one at low chance periodically. Toggle-able by game rule
* Female rulers of count- and duchy-tier landed titles may be "elevated" and become Aspirants, turning to landed succubus rulers to carve out a kingdom or empire of their own. If this goal is successful, they may choose to reveal themselves to the world.
* AI succubi will now passively have a chance to gain mastery levels every year to account to the fact that they are very sex-averse and tends to die early.
* Optional setting to get ticking suspicion if you are too old for your own good as a succubus.
* Added a few travel events.
* Added an additional way to gain succubus ancestry through travelling to a specific barony that is involved in an ancient epic poem. Will not be active without the Earthlike gamerule, but you're free to try. I'm not stopping you.

## Tweaks
* Swapped around a trigger to make it work better.
* Fixed yakshi schemes not having ongoing events.
* Moved Demonology-related on actions to the actual demonology on action file.
* Set up a global variable for cross-mod compatibility reasons.
* Non-Miracle Birth children of a succubus now has succubus ancestry.

## Accreditation
* Mirror/Alter Exotic Features illustration from Silver Rose by rapixer https://www.deviantart.com/rapixer/art/Silver-Rose-commission-808778299
* Achievements illustration from Succube by Jakub Mojrzesz https://www.deviantart.com/jakubmojrzesz/art/Succube-by-Jakub-Mojrzesz-sample-879925880
* Slumber decisions illustration from Sleeping Succubus by Giancarlo Montalbano https://www.artstation.com/artwork/a2Py8
* Conceal/Unconceal Powers decisions illustration from Temptress of the Twisted Night by Adehenne https://www.deviantart.com/adehenne/art/Temptress-of-the-Twisted-Night-957421703
* Revelation decision illustration from Lilith by luis-salas https://www.deviantart.com/luis-salas/art/Lilith-751303305


# Daughers of Lust 0.9

## Features
   **Demonology:** From the demons of Judeo-Christian tradition, to the jinn ruled over by Prophet Sulayman, to the yakshi of India, you can now summon demons to possess your courtiers or vassals to do your bidding! Spanning six different power levels, each demon summonned can range from a slight boost to an utterly monstrous one, if the dawn-bringer smiles on you.
  * Judeo-Christian demons have their trait track XP based on their ranks as laid out in *The Lesser Key of Solomon*. Due to a lack of adequate documentation of any kind of existence of such a hierarchy in Muslim or Indian sources, jinn and yakshi power levels will be randomized, with lower levels being more common.
  * Possessed characters are at risk of receiving a stress spike every year, with the effects less delibitating the higher the trait track experience. These demons would also demand sacrifice periodically in order to sustain their possession, which if not fulfilled can be harmful to the host.
  * In religions not covered by unique named content, unnamed spirits will be available for summon.
  * Demon summoning schemes will drain 10 Sexual Power per phase, and will stall (no advantage gain after phase completion) if the maintenance cost cannot be kept up with.
  * Possessed characters can attempt to **Exorcise** themselves, however will require a lot of time and high learning to succeed.
  * The **Demonology** module is an optional part of Daughters of Lust and can be enabled/disabled through a gamerule, but will be enabled by default.
   Expanded **Succubus trait tracks:** Five trait tracks: Matriarch, Conqueress, Benefactress, Temptress and Sorceress, corresponding to the five primary skills, are now available for the Succubus trait! Accumulate trait experience and become increasingly more powerful, with a slew of boosts awaiting you to find out!
  * **Matriarch:** Attained through siring Miracle Births and Cambions
  * **Conqueress:** Attained through winning battles as commander (losing deducts XP)
  * **Benefactress:** Attained through sponsoring adventurers and defending them against humans in war (betraying them in wars deduct XP)
  * **Temptress:** Attained through having a lot of sex. 
  * **Sorceress:** Attained through completing Succubus Conversion, as well as Demonology schemes (if enabled)
* On becoming a revealed succubus, you will receive some experience for tracks depending on your progression so far.
  * **Matriarch:** per Miracle Birth or Cambion child
  * **Conqueress:** per completely controlled Kingdom-tier title
  * **Benefactress:** per personally held holding at the time of reveal
  * **Temptress:** per lover at time of reveal
  * **Sorceress:** per successful Succubus Conversion scheme (as well as Demonology schemes, if the Demonology module is enabled.)
* **Succubus Realms**: Publicly revealed succubi can now use a special map mode to find which territories are ruled by other succubi, both revealed and hidden. 
* Added a certain nickname and heroic legend available after you defeat a lot of people in combat as a revealed succubus. 

## Tweaks
   **Succubus Conversion** scheme tweaked so that it can be done without being a landed ruler.
* Cooldown for Miracle Births reduced. You will still need 100 Sexual Power for it to trigger.
* Added a frequency game rule for succubus adventurers (added in 0.8.2)

## Other
* Two new event headers. 
* Cleaned up some tech debt.
* Integrated Vanilla Font Expanded [https://steamcommunity.com/sharedfiles/filedetails/?id=2464341091] due to funny behaviour with the yakshi names.
* Added three new game concepts.
* Added white variants of Sappho's Daughter's horns to kickstart the illegal succubus horn trade.
* Add option in Mirror to hide the revealed succubus makeup.

# Daughters of Lust 0.8

## Features
* **Updated for CKIII 1.13.\***
   **Suspicion:** Using Sexual Power abilities will now raise suspicion, and if improperly managed, you may face occasions of being accused of being a succubus!
  * Several settings for suspicion thresholds are available, including an option to 'disable' Suspicion for the classic CDOL experience.
  * Suspicion events fire on a yearly pulse, with less severe notification events being more common at lower levels of suspicion and more severe full events at higher levels of suspicion.
  * Once you reach the highest level of suspicion, you have to not fail three suspicion events, or you will be exposed as a succubus. Suspicion will not decrease if it reaches the highest level.
  * Suspicion does not retroactively block having a succubus secret be exposed through the game's secrets system. 
* **Miracle Birth**: A succubus with a lot of pent up Sexual Power may be prompted the possibility to create a new life with a human female sex partner. When the child is born, the succubus will have the choice to name the child and decide whether the child should be considered child of the succubus or the human woman. (Due to game limitations you can't set both as parents. Blame PDX.)
  * *Note:* There is a five year cooldown after the last miracle birth to do another one. 
   **Hermaphrodite Succubus Corruption:** Repeated sex with a hermaphrodite/futanari succubus can corrupt a non-succubus human and may randomly turn her into one.
  * *Note:* This will drain sexual power if it happens, equivalent to a successful conversion scheme, and will not fire if you have less than 100 sexual power.
* A succubus ruler can choose to sponsor any succubus at court who is not her primary heir to go on an adventure. 
* Added a "tutorial" event chain to properly introduce the process to conceive cambions.

## Tweaks
   **Alter Self** is now a decision box, instead of triggering events to handle the change. Some manner of change caused it to crash on 1.13.
  * A fix now allows it to work even when you have the highest Beauty trait.
* Gold gain from the cambion tutorial is nerfed.
   You will now lose some amount of progress in the **Succubus Conversion** scheme if you cannot afford the 2 Sexual Power per month maintenance cost.
* The *Seasoned Succubus* modifier now includes a slight boost to seduce scheme phase time.

## Other
* Succubus conversion scheme and decisions edited to work with 1.13 changes.

# Daughters of Lust 0.7

## Features

* Added a pseudo-DLC indicator for CDOL to allow for the use of content source (in the same vein of Princes of Darkness).
* **Cambions**: Indulge in your homewrecker fantasies and give some poor noble family a demon child! If a succubus has had sex with a male partner and then have sex with a female partner in the same month (30 days), the succubus will be able to "impregnate" the female partner with a demon child (cambion, or changeling). Cambions are shunned if witchcraft is not accepted. If either child of a parent is a cambion, that child will also be considered a cambion.
  * *Note:* You can still get pregnant normally laying with the male lover while producing a cambion. Consider taking preventive measures to avoid an unwanted pregnancy.
  * *Note:* If the resulting cambion is female, there's a low chance she will inherit Lilith's ancestry and be eligible to be a succubus.
* **Kieva's Lustmarks**: Becoming a succubus gives a random seeded "lust mark" (or sexual demon tattoo, womb tattoo, etc.). If one has been chosen during ruler designer, said lust mark will not be overriden by the randomized one. Lust marks are also available to edit through the barbershop. Cambions will also receive a random lust mark as a reminder of their alleged demonic roots.
  * **Kieva's Lustmarks** will be available as a standalone download with inbuilt use for CDOL.
  * *Seeded* means historical characters (Matilda, Daurama, etc.) will have the same lust mark as determined by factors outside of control, while ruler designer characters or characters spawned after game start will not be under such restrictions.
   **Conceal** and **Restore Succubus Identity**: For a limited time, you can attempt to suppress your succubus powers to evade suspicion and annul any attempt to expose/blackmail your secrets, at the cost of not being able to use your powers. The duration of this suppression scales with your maximum Sexual Power (10 max SP per week). During this time you can choose to restore succubus powers early, but this will not reset the cooldown of the decision to conceal. By default, the cooldown to do this is once every 20 years.
   **Depose Succubus** casus belli: 
  * **Attacker** now has a chance to receive extra troops for the war to equalize with the defender to make it a fairer fight.
  * Fellow succubi can choose to join the **Defender** side to protect a fellow succubus from being deposed and imprisoned -- or betray one of their own.
  * A victorious **Attacker** can choose what to do with the imprisoned succubus - including executing, taking her as a spouse or concubine, or enslaving her. Not all choices are created equal, however - they may draw ire from fellow rulers if they choose to be lenient.
* **Succubus Adventurers**: While a major revealed succubus is present (those that fired the cdol_revelation.0001 / Succubus Announced/Exposed event through being announced or exposed secret), succubus adventurers will periodically attempt to carve out their own succubus realms in the same vein as *Northern Lords'* Northmen invaders. These adventurer succubi, unless they are publicly known through revelation or being exposed, will not fire the "End of a Succubus" event and end the adventurer wave.
  * Succubus adventurers will depart from a random coastal province held by a (public) succubus or someone whose liege is one. They will target eligible duchies in the same large geographical region they departed from.
  * Uses the same reprieve modifier as the one from Northern Lords, just so you don't have too many adventurers running around regardless.
   **Reveal Your True Colors:** In addition to being of an accepted faith, you can also choose to reveal yourself as a succubus if you are powerful enough (at 100 Mastery levels or more while having at least 100 Sexual Power). 
* Added an event informing every ruler within diplomatic range of a revealed or exposed succubus of the succubus's death, should that ever happen. This can fire as a result of a deposer winning a Depose Succubus war, through assassination, or through other ways that can cause the death of a succubus.
   **Alter Exotic Features:** A publicly revealed succubus will have the choice to alter so-called "exotic features" - horns, skin pigmentation, the like.
  * Horns can also be selected through the barbershop.
   **Achievements:** Daughters of Lust now come with (pseudo-)achievements! Viewable atop the decision tab once you have confirmed your succubus ancestry, these achievements serve as a way to commemorate your progress as well as a set of "goals" to accomplish in a save. These achievements are not cross-save compatible.


## Tweaks

   **Hypnotize** now utilizes a custom hook that causes medium stress on the hypnotized character when used.
   Reordered the triggered localization for the **Succubus** trait name so that **Leannán Sídhe** actually shows up if you are Goidelic/Brythonic.
* Fixed triggered descriptions for cdol_revelation.0001 / Succubus Announced/Exposed event.
* Added an option to instantly trigger the transform event in the start scenario event for the purposes of debugging.
   Fixed a condition block that makes **Reveal Your True Colors** un-takable despite fulfilling the Accepted Witchcraft condition.
* The event that initially transforms a character to a succubus will now always give secret, with characters of faiths accepting of witchcraft giving a follow-up event that gives them the chance to reveal themselves immediately or stay secret (effectively working as an alternate Reveal Your True Colors)

## Localization

   Flavor text for **Incite Rivalry** and **Incite Lust** now have proper localization.
   Removed references to recipient in flavor text for **Fascinate**, **Mesmerize** and **Hypnotize** since they were not working.
* Added flavor notification text for **Sense Secrets**
   Added missing **(untranslated)** localizations to other languages. These untranslated keys are located in files appended with "untrans_l_<language name>".

## Other

* Removed an unusued illustration that otherwise took up too much space.
* Integrated Cheri's Lewd COAs for a very specific purpose you will know as you play.

## Accreditation

* Cambion trait icon provided by Shaysonio on the Carnalitas Discord server.
* Succubus Vanquished illustration edited from Succubus by telthona [https://www.deviantart.com/telthona/art/Succubus-506191974]
* Horns adapted from Sappho's Daughter II [https://steamcommunity.com/sharedfiles/filedetails/?id=2863937956] by Nihilist

# Daughters of Lust 0.6.1

## Features

* Added **Depose Succubus**, a casus belli for non-succubus rulers against (publicly revealed) succubi with the aim to dethrone and imprison them to free the land of sin.
* Added a decision to reveal yourself as a succubus if your faith accepts witchcraft. **This decision is irreversible.**
* Added an event informing every ruler within diplomatic range of a revealed or exposed succubus that there is in fact a succubus near them. This event fires after the aforementioned revealing decision or if a succubus' succubus secret is exposed.
**[The features above are subject to change and expansion as the mod develops.]**
   Added **Toggle Drain**, an option that allows automating post-sex succubus draining. Comes in three options: **Manual** (as per regular CDOL behaviour), **Always** and **Never**. Access by right-clicking your own portrait, select **  Toggle Drain Mode"** and choose between one of the three modes. New succubi will have drain set at **Manual** by default.
* Added **Succubus Breastfeeding**, a character interaction a succubus can use on own children, consorts, concubines and lovers. As the name implies, this allows the succubus to breastfeed the allowed characters, giving them an opinion boost and a small, beneficial temporary modifier. This interaction requires you to be a succubus (obviously), have a nominal amount of sexual power and have a certain level of lactation.
* Succubi lactation after sex and ability use has increased maximum milk capacity scaling with the number of Seasoned Succubus (equivalent to 100 Mastery) modifiers. Maximum milk capacity increases by 50 for every Seasoned Succubus modifier. (Requires game rule to be enabled)
* Sexual power cap now scales with the number of Seasoned Succubus (equivalent to 100 Mastery) modifiers, increasing by 10 for every Seasoned Succubus modifier.
* Extra sexual power drain from post-sex succubus draining events decreased from 10 to 5, but will now scale with the number of Seasoned Succubus (equivalent to 100 Mastery) modifiers, increasing by 1 for every Seasoned Succubus modifier.

## Tweaks

   The interactions **Inspire**, **Torment**, and **Fascinate** have been appended with the "recent sex partner" requirement.
* Hostile interactions now have a diplomatic range requirement to see. (so that you don't accidentally see it when you right-click the ruler of Persia)

## Accreditation

* Reveal Your True Colours illustration edited from Demon of Lust by shizen1102 https://www.deviantart.com/shizen1102/art/Demon-of-Lust-886347060

# Daughters of Lust 0.6

## Localization

* Localization for new features were added. English only for now.

## Features

   Added **Inspire** (35): Give someone a stat boost after sleeping with them. On rare occasions they may even become Inspired. 
   Added **Inspire Lust** (45): Similar to "Incite Rivalry", but makes two targets lovers instead.
   Added **Hypnotize** (50): Gain strong hook on someone after sleeping with them.
   Integrated **Drain Prisoner** (50): Gain sexual power and mastery from a prisoner. (Originally by moonimpish)
   Added **Alter Personality** (60): Alter one personality trait of a character for a random one after sleeping with them.
   Added **Sense Secrets** (70): Learn all Secrets of someone after sleeping with them.
   Added **Mindbreak** (80): Massive personality change on someone after sleeping with them. Three options are available: Random, Random with guaranteed Lustful, and Invert.
   Integrated **Turn Into Lover** (80): Turn someone into your lover after sleeping with them, if they haven't already been yours. (Originally by moonimpish)
   Added **Unsoul** (90): Make someone die or become Incapable after sleeping with them. 
   Added **Succubus Conversion** (100): Unlocks a scheme to turn a human female to a succubus. (**NOTE:** While generally the scheme functions, it is currently very much a copy of the vanilla game's Convert to Witch scheme, and the (pretty much) unchanged localisation reflects this. It is possible that some aspects of the scheme may still not work.)
* Added **Seasoned Succubus**, an experimental measure to condense modifiers. After every 100 Succubus Mastery stacks, these will get condensed into one Seasoned Succubus modifier, which carries the effect of 100 Succubus Mastery modifiers. This was implemented to condense modifiers and make the character screen not lag out every time you open due to having shagged too many people.
