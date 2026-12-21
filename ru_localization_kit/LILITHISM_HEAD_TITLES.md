# Separate titles for male and female heads of Lilithist faiths

## What players may see

A woman can appear as “High Priest” in English. The Russian translation currently uses «Верховная жрица» (High Priestess) for the shared key because the four starting faiths have female-only clergy. A male head of a player-created faith can therefore receive a feminine title. This is a risk identified by inspecting the scripts. In-game reproduction is still pending.

## Minimal change

In `common/religion/religion_types/carnd_lilith_religion.txt` (localization block, lines 267–269 in the reviewed version), both personal titles currently point to `carnd_lilith_religion_religious_head_title`. Keep the existing default key and change only the female binding.

```txt
ReligiousHeadName = carnd_lilith_religion_religious_head_title
ReligiousHeadNameFemale = carnd_lilith_religion_religious_head_title_female
ReligiousHeadTitleName = carnd_lilith_religion_religious_head_title_name
```

Update the existing default entry and add the female entry under the existing language header in each localization file. Keep the files in UTF-8 with BOM. Avoid duplicate definitions.

`localization/english/religion/carnd_lilith_religion_l_english.yml`

```yaml
  carnd_lilith_religion_religious_head_title: "High Priest"
  carnd_lilith_religion_religious_head_title_female: "High Priestess"
```

`localization/russian/religion/carnd_lilith_religion_l_russian.yml`

```yaml
  carnd_lilith_religion_religious_head_title: "Верховный жрец"
  carnd_lilith_religion_religious_head_title_female: "Верховная жрица"
```

Ship both bindings and translations together. Notify other translators about the new key. The institution name uses ReligiousHeadTitleName and can stay unchanged. No doctrine changes are required.

## Preserve faith-specific titles

Check each active override in `common/religion/rite_types/carnd_lilith_rites.txt`. A generic female title might otherwise replace a rite-specific one. Bind the two personal fields explicitly in each affected localization block. Keep existing English titles that work for both genders by making the new English entry an alias of the original.

| Rite and current line | Default key | Suggested female key | Russian default / female |
|---|---|---|---|
| Red Rose, 49 | carnd_lilith_redrose_religious_head_title | carnd_lilith_redrose_religious_head_title_female | Верховный жрец Красной Розы / Верховная жрица Красной Розы |
| Ebon Rose, 99 | carnd_lilith_ebonrose_religious_head_title | carnd_lilith_ebonrose_religious_head_title_female | Верховный жрец Чёрной Розы / Верховная жрица Чёрной Розы |
| Eosphoros, 148–149 | cdol_eosphoros_religious_head_title | cdol_eosphoros_religious_head_title_female | Несущий рассвет / Несущая рассвет |

For Eosphoros, also check the active override in `common/religion/faith_types/carnd_lilith_faiths.txt` around line 203. Keep the faith and rite bindings consistent. The Eosphoros entries belong in the cdol_religion localization files. Leave the commented Serpentine override disabled so that the generic pair can apply.

## In-game verification

1. Check all four original faiths with female heads. Both Roses and Eosphoros should retain their specific titles. Check the generic title on Serpentine.
2. Create a derived faith with a spiritual head and clergy of either gender. Test a male and a female holder under the same doctrine, using succession or a test save. Repeat with a male-only clergy doctrine where available.
3. Compare the character tooltip, faith window and title holder display in English and Russian. The personal title should follow the holder. The institution name should remain stable.
4. Save and reload. Check for raw keys and missing localization errors. If a screen still shows the wrong form, identify which faith, rite or title supplies its text before changing any shared keys.
