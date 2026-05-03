key_extra = {
    'gems', 'modifier', 'dungeon_item_level', 'upgrade_level', 'enchantments', 'dye_item', 'item_tier',
    'hecatomb_s_runs', 'eman_kills',
    'baseStatBoostPercentage', 'boosters', 'runes', 'stats_book', 'power_ability_scroll',
    'divan_powder_coating', 'thunder_charge', 'tuned_transmission',
    'ethermerge', 'farming_for_dummies_count', 'talisman_enrichment', 'polarvoid', 'mined_crops',
    'bookworm_books', 'ability_scroll',
    'drill_part_fuel_tank', 'boss_tier', 'blood_god_kills', 'winning_bid', 'collected_coins', 'wet_book_count',
    'sinker', 'line', 'hook', 'pelts_earned',
    'gilded_gifted_coins', 'additional_coins', 'skin', 'mana_disintegrator_count', 'jalapeno_count',
    'art_of_war_count', 'magma_cube_absorber', 'spider_kills',
    'chimera_found', 'logs_cut', 'absorb_logs_chopped', 'wood_singularity_count', 'artOfPeaceApplied',
    'zombie_kills', 'drill_part_engine', 'pandora_rarity',
    'necromancer_souls', 'rarity_upgrades', 'hot_potato_count', 'drill_part_upgrade_module', 'blaze_consumer',
    'handles_found'
}

gem_types = {'RUBY', 'AMBER', 'TOPAZ', 'JADE', 'SAPPHIRE', 'AMETHYST', 'JASPER', 'OPAL', 'AQUAMARINE', 'CITRINE', 'ONYX', 'PERIDOT'}

qualities = {'ROUGH', 'FLAWED', 'FINE', 'FLAWLESS', 'PERFECT'}

rarities_mapping = {'common': 1, 'uncommon': 2, 'rare': 3, 'epic': 4,
                 'legendary': 5, 'mythic': 6, 'divine': 7, 'special': 8}

key_text_value = {'modifier', 'power_ability_scroll', 'drill_part_fuel_tank', 'drill_part_engine',
                   'drill_part_upgrade_module', 'talisman_enrichment', 'pandora_rarity'}

cosmetic_stuff = {'skin', 'runes', 'dye_item', 'name'}

filter_features = {
    'souls': {'master_catacombs_floor_one', 'master_catacombs_floor_two', 'master_catacombs_floor_three', 'master_catacombs_floor_five', 'master_catacombs_floor_six', 'master_catacombs_floor_seven'},
    'modifiers': {'withered', 'renowned', 'blessed', 'ancient', 'necrotic', 'stellar', 'snowy', 'groovy', 'spiritual', 'jaded', 'rooted', 'fabled',
                              'waxed', 'loving', 'strengthened', 'squeaky', 'aote_stone', 'fleet', 'festive', 'mossy', 'treacherous', 'salty', 'suspicious',
                              'dimensional', 'auspicious', 'spiked', 'scraped', 'submerged', 'chomp', 'unpleasant', 'bountiful', 'warped', 'fanged', 'lustrous',
                              'heated', 'blood_shot','lucky', 'ambered'},
    'enchantments': {'protection', 'growth', 'experience', 'looting', 'rejuvenate', 'sharpness', 'luck', 'first_strike',
                     'critical', 'giant_killer', 'vampirism', 'execute',
                     'cubism', 'ender_slayer', 'cleave', 'life_steal', 'efficiency', 'lethality', 'venomous',
                     'thunderlord', 'ultimate_wise', 'power', 'snipe', 'ultimate_wisdom',
                     'piercing', 'syphon', 'dragon_hunter', 'fortune', 'replenish', 'PROSECUTE', 'harvesting',
                     'ultimate_legion', 'chance', 'cultivating', 'pesterminator', 'ultimate_soul_eater',
                     'champion', 'mana_vampire', 'dedication', 'strong_mana', 'transylvanian', 'thunderbolt',
                     'ferocious_mana', 'blessing', 'compact', 'hardened_mana', 'overload',
                     'ultimate_one_for_all', 'ultimate_combo', 'pristine', 'ultimate_swarm', 'smarty_pants',
                     'mana_steal', 'green_thumb', 'expertise', 'ultimate_refrigerate', 'hecatomb',
                     'lapidary', 'toxophilite', 'ultimate_reiterate', 'tabasco', 'reflection', 'absorb', 'smoldering',
                     'ultimate_habanero_tactics', 'ultimate_flash', 'paleontologist',
                     'ultimate_chimera', 'quick_bite', 'quantum', 'ice_cold', 'divine_gift', 'tidal', 'small_brain',
                     'vicious', 'ultimate_bobbin_time', 'ultimate_fatal_tempo',
                     'ultimate_the_one', 'ultimate_rend', 'ultimate_inferno', 'counter_strike'
                     },
    'pet_held_item': {'dwarf_turtle_shelmet', 'crochet_tiger_plushie', 'green_bandana', 'bejeweled_collar', 'pet_item_exp_share', 'pet_item_textbook',
     'pet_item_lucky_clover', 'antique_remedies', 'pet_item_spooky_cupcake', 'yellow_bandana', 'pet_item_quick_claw', 'pet_item_titanium_minecart',
     'pet_item_tier_boost', 'edible_seaweed', 'pet_item_bubblegum', 'burnt_texts', 'minos_relic', 'brown_bandana', 'uncommon_party_hat', 'reaper_gem',
     'pet_item_toy_jerry', 'pet_item_saddle', 'four_eyed_fish', 'all_skills_super_boost'}
}

ignoreCols = [
    'auction_id','price', 'item_id', 'item_tier', 'baseStatBoostPercentage', 'boss_tier',
    'winning_bid', 'collected_coins', 'logs_cut', 'absorb_logs_chopped', 'wood_singularity_count', 'zombie_kills', 'modifier_ancient', 'modifier_necrotic']


upgradeLimits = {
'armor': {
    'protection': 5, 'growth': 5, 'ferocious_mana': 5, 'strong_mana': 5, 'hardened_mana': 5,
    'pesterminator': 2, 'smarty_pants': 1, 'thorns': 3
},
'sword': {
    'luck': 5, 'critical': 5, 'cleave': 5, 'looting': 3, 'ender_slayer': 5, 'experience': 3,
    'vampirism': 5, 'execute': 5, 'life_steal': 3, 'giant_killer': 5, 'venomous': 5, 'first_strike': 4, 'thunderlord': 5, 'sharpness': 5, 'cubism': 5, 'lethality': 5,
    'syphon': 3, 'ultimate_combo': 5, 'thunderbolt': 6, 'mana_steal': 3,
}, #syphon = drain, devs didn't change enchant_id?
'drill': {
    'experience': 3, 'efficiency': 5, 'fortune': 3, 'harvesting': 5
},

'fishing_rods': {
    'blessing': 5,
},

'bow': {
    'chance': 4, 'piercing': 1, 'snipe': 3, 'power': 5, 'ultimate_rend': 1
},
'equipment': {
    'quantum': 4
},
'extra': {'dungeon_item_level': 5, 'upgrade_level': 5, 'hot_potato_count': 10}
}



































#old

onehot_mapping_one_many = {'enchantments': {'protection', 'growth', 'experience', 'looting', 'rejuvenate', 'sharpness', 'luck', 'first_strike',
                     'critical', 'giant_killer', 'vampirism', 'execute',
                     'cubism', 'ender_slayer', 'cleave', 'life_steal', 'efficiency', 'lethality', 'venomous',
                     'thunderlord', 'ultimate_wise', 'power', 'snipe', 'ultimate_wisdom',
                     'piercing', 'syphon', 'dragon_hunter', 'fortune', 'replenish', 'PROSECUTE', 'harvesting',
                     'ultimate_legion', 'chance', 'cultivating', 'pesterminator', 'ultimate_soul_eater',
                     'champion', 'mana_vampire', 'dedication', 'strong_mana', 'transylvanian', 'thunderbolt',
                     'ferocious_mana', 'blessing', 'compact', 'hardened_mana', 'overload',
                     'ultimate_one_for_all', 'ultimate_combo', 'pristine', 'ultimate_swarm', 'smarty_pants',
                     'mana_steal', 'green_thumb', 'expertise', 'ultimate_refrigerate', 'hecatomb',
                     'lapidary', 'toxophilite', 'ultimate_reiterate', 'tabasco', 'reflection', 'absorb', 'smoldering',
                     'ultimate_habanero_tactics', 'ultimate_flash', 'paleontologist',
                     'ultimate_chimera', 'quick_bite', 'quantum', 'ice_cold', 'divine_gift', 'tidal', 'small_brain',
                     'vicious', 'ultimate_bobbin_time', 'ultimate_fatal_tempo',
                     'ultimate_the_one', 'ultimate_rend', 'ultimate_inferno', 'counter_strike'
                     },
                           'souls': {'master_catacombs_floor_one', 'master_catacombs_floor_two', 'master_catacombs_floor_three', 'master_catacombs_floor_five',
                  'master_catacombs_floor_six', 'master_catacombs_floor_seven'}}

onehot_mapping_one = {
    'modifiers': {'withered', 'renowned', 'blessed', 'ancient', 'necrotic', 'stellar', 'snowy', 'groovy', 'spiritual',
                 'jaded', 'rooted', 'fabled', 'waxed', 'loving', 'strengthened',
                 'squeaky', 'aote_stone', 'fleet', 'festive', 'mossy', 'treacherous', 'salty', 'suspicious',
                 'dimensional', 'auspicious', 'spiked', 'scraped', 'submerged', 'chomp',
                 'unpleasant', 'bountiful', 'warped', 'fanged', 'lustrous', 'heated', 'blood_shot', 'lucky', 'ambered'},
    'power_ability_scroll' : {'jasper_power_scroll', 'sapphire_power_scroll', 'ruby_power_scroll', 'amethyst_power_scroll', 'opal_power_scroll', 'amber_power_scroll'},
    'drill_part_upgrade_module' : {
        'starfall_seasoning', 'goblin_omelette_sunny_side', 'goblin_omelette_spicy', 'goblin_omelette_pesto',
        'goblin_omelette', 'goblin_omelette_blue_cheese',
        'tungsten_keychain'
    },
    'talisman_enrichment' : {'critical_chance', 'speed', 'intelligence', 'critical_damage', 'strength', 'defense',
                             'health', 'MAGIC_FIND', 'ferocity',
                             'sea_creature_chance', 'attack_speed', 'walk_speed'
                             },
    'skin': {},
    'drill_part_fuel_tank' : {'mithril_fuel_tank', 'titanium_fuel_tank', 'gemstone_fuel_tank', 'perfectly_cut_fuel_tank'},
    'drill_part_engine' : {'mithril_drill_engine', 'titanium_drill_engine', 'ruby_polished_drill_engine',
                           'sapphire_polished_drill_engine', 'amber_polished_drill_engine'},
    'hook_name': {'common_hook', 'hotspot_hook', 'phantom_hook', 'treasure_hook'},
    'line_name': {'speedy_line', 'shredded_line', 'titan_line'},
    'sinker_name': {'chum_sinker', 'festive_sinker', 'hotspot_sinker', 'icy_sinker', 'junk_sinker', 'prismarine_sinker',
                    'sponge_sinker', 'stingy_sinker'},
    'pet_held_item': {'dwarf_turtle_shelmet', 'crochet_tiger_plushie', 'green_bandana', 'bejeweled_collar', 'pet_item_exp_share', 'pet_item_textbook',
     'pet_item_lucky_clover', 'antique_remedies', 'pet_item_spooky_cupcake', 'yellow_bandana', 'pet_item_quick_claw', 'pet_item_titanium_minecart',
     'pet_item_tier_boost', 'edible_seaweed', 'pet_item_bubblegum', 'burnt_texts', 'minos_relic', 'brown_bandana', 'uncommon_party_hat', 'reaper_gem',
     'pet_item_toy_jerry', 'pet_item_saddle', 'four_eyed_fish', 'all_skills_super_boost'}
}
key_extra_extra_dataframe = {'modifier', 'power_ability_scroll', 'drill_part_fuel_tank', 'drill_part_engine',
                   'drill_part_upgrade_module', 'talisman_enrichment', 'pandora_rarity', 'skin'}

key_extra_dataframe = {
    'dungeon_item_level', 'upgrade_level', 'item_tier', 'hecatomb_s_runs', 'eman_kills',
    'baseStatBoostPercentage', 'stats_book', 'divan_powder_coating', 'thunder_charge', 'tuned_transmission',
    'ethermerge', 'farming_for_dummies_count', 'polarvoid', 'mined_crops', 'bookworm_books',
    'boss_tier', 'blood_god_kills', 'winning_bid', 'collected_coins', 'wet_book_count', 'pelts_earned',
    'gilded_gifted_coins', 'additional_coins', 'mana_disintegrator_count', 'jalapeno_count', 'art_of_war_count',
    'magma_cube_absorber', 'spider_kills',
    'chimera_found', 'logs_cut', 'absorb_logs_chopped', 'wood_singularity_count', 'artOfPeaceApplied', 'zombie_kills',
    'rarity_upgrades', 'hot_potato_count', 'blaze_consumer', 'handles_found'
}

#keys_remove = {'seller', 'seller_profile', 'buyer', 'buyer_profile', 'timestamp'}