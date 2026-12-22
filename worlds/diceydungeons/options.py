from dataclasses import dataclass

from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle, DefaultOnToggle, OptionSet

from .data.game_data import item_metadata

# Defined for location creation
MAXIMUM_CHECKS_PER_CHEST: int = 5
MAXIMUM_CHECKS_PER_SHOP: int = 5
MAXIMUM_CHECKS_PER_TRADE: int = 5
MAXIMUM_DICE_SHARDS_PER_DIE: int = 5
MAXIMUM_BONUS_DICE_SHARDS: int = 12

class Goal(Choice):
    '''
    Determines the goal condition for Dicey Dungeons.

    all_episodes: Must complete all 6 episodes for all chosen characters.
    episode_count: Must complete a set number of episodes across all characters, value
    determined by the Goal Episodes options.
    backstage_one_bonus_round: Must complete the Backstage finale after it is unlocked by beating a single Bonus Round (Episode 6).
    backstage_all_bonus_rounds: Must complete the Backstage finale AND all 6 Bonus Rounds (Episode 6).
    NOTE: If playing with Open World episode progression, you probably have access to Backstage right away. Episode 6 requirements stay the same though.
    '''
    display_name = "Goal"
    
    option_all_episodes = 0
    option_episode_count = 1
    option_backstage_one_bonus_round = 2
    option_backstage_all_bonus_rounds = 3

    default = option_all_episodes

class EpisodeGoal(Range):
    '''
    Determines the number of episodes which must be completed across all characters
    to goal.
    NOTE: Only takes effect when Goal is "Episode Count".
    NOTE 2: Value must not exceed 6 * the number of characters you have selected!
    '''
    display_name = "Episode Goal"
    range_start = 0
    range_end = 36
    default = 6

class ChecksPerChest(Range):
    '''
    Determines the number of AP items that can
    be found within any individual chest (e.g. 
    in Episode 1, Floor 1 chest) across runs (1 per run).
    '''
    display_name = "Checks per chest"
    range_start = 0
    range_end = MAXIMUM_CHECKS_PER_CHEST
    default = 1

class ChecksPerShop(Range):
    '''
    Determines the number of AP items that generate
    for any individual shop (e.g. 
    in Episode 1, Floor 2 shop). Also determines the number
    (up to 3) of items in a shop which can be AP at a time.
    Items above 3 will fill in to those shops as they're
    purchased (aka as the location checks are sent).
    '''
    display_name = "Checks per shop"
    range_start = 0
    range_end = MAXIMUM_CHECKS_PER_SHOP
    default = 2

class ChecksPerTrade(Range):
    '''
    Determines the number of AP items that generate
    for any individual trade (e.g. 
    in Episode 1, Floor 4 trade). Only one will be
    given at a time. (Adds 1 check per episode)
    '''
    display_name = "Checks per trade"
    range_start = 0
    range_end = MAXIMUM_CHECKS_PER_TRADE
    default = 1

class Levelsanity(DefaultOnToggle):
    '''
    Determines whether level up rewards grants checks
    (Adds 5 checks for each episode)
    '''
    display_name = "Levelsanity"

class SplitDice(Toggle):
    '''
    Determines whether Dice Shards are required to receive
    dice when leveling up. Shared across episodes.
    Note: Also affects Robot's CPU, and Witch's prepared spells and upgraded slots.
    Note: Some of Jester's episodes are not affected by this setting.
    '''
    display_name = "Split Dice"

class DiceShardsPerDie(Range):
    '''
    Determines number of pieces to split each level up die into. 
    Only takes effect if Split Dice is On. 
    (Adds 3 items for each Dice Shard per Die)
    '''
    display_name = "Dice Shards Per Die"
    range_start = 0
    range_end = MAXIMUM_DICE_SHARDS_PER_DIE
    default = 0

class SpareDiceShards(Range):
    '''
    Includes bonus dice shards, to make getting your dice 
    a little easier.
    Only takes effect if Split Dice is On.
    (Adds items equal to setting)
    '''
    display_name = "Bonus Dice Shards"
    range_start = 0
    range_end = MAXIMUM_BONUS_DICE_SHARDS
    default = 0

class EpisodeProgression(Choice):
    '''
    Determines how you gain access to Episodes. This affects logic as well.

    vanilla: Episodes are unlocked as normal: 
    Episode 4 requires any 2 prior episodes to be completed. 
    3 for Episode 5, and 4 for Episode 6.

    open_world: All episodes are available from start. 
    Note: This uses base save, so you must have unlocked 
    all episodes prior for this to work.
    '''

    display_name = "Episode progression"

    option_vanilla = 0
    option_open_world = 1

    default = option_vanilla

class ShopSelection(Choice):
    '''
    Determines what is purchasable in shops.

    vanilla: All shops which would normally have non-equipment choices
    (like Warrior Floor 5 shops) have that available, along with
    AP items / checks / filler.

    items_only: All shops will only include AP items / checks / filler
    and will not include health or upgrades.
    '''

    display_name = "Shop Selection"

    option_vanilla = 0
    option_items_only = 1

    default = option_vanilla

class SkipCutscenes(DefaultOnToggle):
    '''
    Select whether you want to skip cutscenes before and 
    after episodes, as well as the tutorial at the 
    beginning of the game.
    '''
    display_name = "Skip cutscenes"

class EquipmentAvailability(Choice):
    '''
    Determines where received Equipment can be found in-game.

    vanilla: Equipment will be bound to the episodes or locations
    (chest/shop/etc) it can be found in the base game.

    open: Equipment can spawn in any episode/location.
    '''

    display_name = "Equipment Availability"

    option_vanilla = 0
    option_open = 1

    default = option_open

class Warrior2DisableCurse(Toggle):
    '''
    If playing as Warrior, disable the Curse status for Episode 2.
    '''
    display_name = "Warrior Episode 2 - Disable Curse"

class Warrior3RemoveHPDecreaseOnLevel(Toggle):
    '''
    If playing as Warrior, prevent HP loss on level up.
    '''
    display_name = "Warrior Episode 3 - Prevent HP Loss"

class Inventor3RemoveRust(Toggle):
    '''
    If playing as Inventor, prevent Rust from degrading your equipment.
    Equipment will function just like other Inventor episodes.
    '''
    display_name = "Inventor Episode 3 - Prevent Rust"

class Inventor3StartWithGrindstone(Toggle):
    '''
    If playing as Inventor, start Episode 3 (Rust) with a Grindstone.
    Helps alleviate some pain from Levelsanity taking away guaranteed Grindstone.
    '''
    display_name = "Inventor Episode 3 - Start with Grindstone"

class WitchStartWithHarvestScythe(Toggle):
    '''
    If playing as Witch, start episodes 1, 2, 4, and 5 with Harvest Scythe.
    Gives a fun use for sent AP checks (if playing with Remove Checks When Sent off)
    '''
    display_name = "Witch - Start with Harvest Scythe"

class UpgradeEquipment(Choice):
    '''
    Choose whether you'd like any equipment upgraded that wouldn't otherwise be.
    
    vanilla: No equipment is upgraded that wouldn't be upgraded in base game.

    starting equipment: Your starting equipment is upgraded, all other equipment stays the same.

    all equipment: All equipment is upgraded, like Warrior Episode 2. Upgrades in episodes are converted to Copy blueprints.

    NOTE: Witch will have all spell slots upgraded and prepared, but only for upgrade All equipment. And for Witch Episode 6, this kicks in at start of first combat.

    NOTE: Jester's Booster packs will not be upgraded.
    '''

    display_name = "Upgrade Equipment"

    option_vanilla = 0
    option_starting_equipment = 1
    option_all_equipment = 2

    default = option_vanilla

class ReleaseEpisodesWhenCompleted(Toggle):
    '''
    Release any checks in an Episode when that episode is beaten.
    Prevents need to replay episodes once they are beaten.
    '''

    display_name = "Release Episodes When Completed"

class Character(OptionSet):
    '''
    Determines which characters you would like to play as. 
    Each character adds several hours to expected completion time.
    Options are 'Warrior', 'Thief', 'Robot', 'Inventor', 'Witch', and 'Jester'.
    '''

    display_name = "Characters"

    valid_keys = {"Warrior", "Thief", "Robot", "Inventor", "Witch", "Jester"}

    default = {"Warrior"}

class ExcludedEquipment(OptionSet):
    '''
    Excludes certain equipment from item generation. 
    Missing equipment is replaced with filler, so consider adjusting location options 
    to include fewer overall checks if removing a lot of equipment this way.
    '''

    display_name = "Excluded Equipment"
    valid_keys = set(item_metadata.keys())

class UseEquipmentFromAnyCharacter(Toggle):
    '''
    Allows ANY equipment in the game to be found, rather than just that accessible by your character.
    DEFINITELY can break logic, as some equipment will be unusable! Be very wary of this setting.
    If not playing as Robot, check out preset any-equipment-non-robot for recommended Excluded Equipment.
    Open equipment availability MUST be on to use this option!
    '''

    display_name = "Use equipment from any character"

class RandomizeGadgets(Choice):
    '''
    Change the gadget of some equipment into "Random Gadget", which will produce a random
    gadget's effect each time it is used.

    vanilla: No equipment is changed.

    filler only: Only filler items will be affected (filler otherwise acts like scrap).

    all equipment: All equipment will have their gadgets replaced.
    '''

    display_name = "Randomize Gadgets"

    option_vanilla = 0
    option_filler_only = 1
    option_all_equipment = 2

    default = option_vanilla

class RemoveChecksWhenSent(DefaultOnToggle):
    '''
    Remove AP checks from your equipped items when the check is sent to the client.
    Useful to have off if you want to use them as gadgets for Inventor.
    Or if you want to Harvest Scythe them as Witch.
    NOTE: Jester cards are always removed, because I don't think those are useful ever?
    '''

    display_name = "Remove Checks When Sent"

@dataclass
class DiceyDungeonsOptions(PerGameCommonOptions):
    goal: Goal
    episode_goal: EpisodeGoal
    levelsanity: Levelsanity
    checks_per_chest: ChecksPerChest
    checks_per_shop: ChecksPerShop
    checks_per_trade: ChecksPerTrade
    split_dice: SplitDice
    dice_shards_per_die: DiceShardsPerDie
    spare_dice_shards: SpareDiceShards
    episode_progression: EpisodeProgression
    shop_selection: ShopSelection
    skip_cutscenes: SkipCutscenes
    equipment_availability: EquipmentAvailability
    warrior_2_disable_curse: Warrior2DisableCurse
    warrior_3_remove_hp_decrease_on_level: Warrior3RemoveHPDecreaseOnLevel
    inventor_3_remove_rust: Inventor3RemoveRust
    inventor_3_start_with_grindstone: Inventor3StartWithGrindstone
    witch_start_with_harvest_scythe: WitchStartWithHarvestScythe
    upgrade_equipment: UpgradeEquipment
    release_episodes_when_completed: ReleaseEpisodesWhenCompleted
    character: Character
    excluded_equipment: ExcludedEquipment
    randomize_gadgets: RandomizeGadgets
    remove_checks_when_sent: RemoveChecksWhenSent
    use_equipment_from_any_character: UseEquipmentFromAnyCharacter

option_groups = [
    OptionGroup(
        "Goal Options",
        [Goal, EpisodeGoal]
    ),
    OptionGroup(
        "Location Options",
        [Levelsanity, ChecksPerShop, ChecksPerChest, ChecksPerTrade],
    ),
    OptionGroup(
        "Dice Options",
        [SplitDice, DiceShardsPerDie, SpareDiceShards]
    ),
    OptionGroup(
        "Gameplay Options",
        [EpisodeProgression, ShopSelection, Character, ExcludedEquipment, UseEquipmentFromAnyCharacter, RandomizeGadgets]
    ),
    OptionGroup(
        "Quality of Life",
        [SkipCutscenes, EquipmentAvailability, Warrior2DisableCurse, Warrior3RemoveHPDecreaseOnLevel, Inventor3RemoveRust, Inventor3StartWithGrindstone, WitchStartWithHarvestScythe, UpgradeEquipment, ReleaseEpisodesWhenCompleted, RemoveChecksWhenSent]
    )
]

option_presets = {
    "dev-recommended": {
        "goal": Goal.default,
        "episode_goal": 6,
        "levelsanity": True,
        "checks_per_chest": 1,
        "checks_per_shop": 2,
        "checks_per_trade": 1,
        "split_dice": False,
        "dice_shards_per_die": 0,
        "spare_dice_shards": 0,
        "episode_progression": EpisodeProgression.default,
        "shop_selection": ShopSelection.default,
        "skip_cutscenes": True,
        "equipment_availability": EquipmentAvailability.default,
        "warrior_2_disable_curse": False,
        "warrior_3_remove_hp_decrease_on_level": False,
        "inventor_3_remove_rust": False,
        "inventor_3_start_with_grindstone": False,
        "witch_start_with_harvest_scythe": False,
        "upgrade_equipment": UpgradeEquipment.default,
        "release_episodes_when_completed": False,
        "character": Character.default,
        "excluded_equipment": ExcludedEquipment.default,
        "randomize_gadgets": RandomizeGadgets.default,
        "remove_checks_when_sent": RemoveChecksWhenSent.default,
        "use_equipment_from_any_character": False
    },
    "check-lover": {
        "goal": Goal.option_backstage_all_bonus_rounds,
        "episode_goal": 36,
        "levelsanity": True,
        "checks_per_chest": 3,
        "checks_per_shop": 3,
        "checks_per_trade": 3,
        "split_dice": True,
        "dice_shards_per_die": 3,
        "spare_dice_shards": 6,
        "episode_progression": EpisodeProgression.option_open_world,
        "shop_selection": ShopSelection.option_items_only,
        "skip_cutscenes": True,
        "equipment_availability": EquipmentAvailability.option_vanilla,
        "warrior_2_disable_curse": False,
        "warrior_3_remove_hp_decrease_on_level": True,
        "inventor_3_remove_rust": False,
        "inventor_3_start_with_grindstone": False,
        "witch_start_with_harvest_scythe": False,
        "upgrade_equipment": UpgradeEquipment.default,
        "release_episodes_when_completed": False,
        "character": {"Warrior", "Thief", "Robot", "Inventor", "Witch", "Jester"},
        "excluded_equipment": ExcludedEquipment.default,
        "randomize_gadgets": RandomizeGadgets.default,
        "remove_checks_when_sent": RemoveChecksWhenSent.default,
        "use_equipment_from_any_character": False
    },
    "inventor-recommended": {
        "goal": Goal.default,
        "episode_goal": 6,
        "levelsanity": True,
        "checks_per_chest": 1,
        "checks_per_shop": 1,
        "checks_per_trade": 0,
        "split_dice": False,
        "dice_shards_per_die": 0,
        "spare_dice_shards": 0,
        "episode_progression": EpisodeProgression.default,
        "shop_selection": ShopSelection.default,
        "skip_cutscenes": True,
        "equipment_availability": EquipmentAvailability.default,
        "warrior_2_disable_curse": False,
        "warrior_3_remove_hp_decrease_on_level": False,
        "inventor_3_remove_rust": True,
        "inventor_3_start_with_grindstone": False,
        "witch_start_with_harvest_scythe": False,
        "upgrade_equipment": UpgradeEquipment.default,
        "release_episodes_when_completed": True,
        "character": {"Inventor"},
        "randomize_gadgets": RandomizeGadgets.option_filler_only,
        "excluded_equipment": ExcludedEquipment.default,
        "remove_checks_when_sent": False,
        "use_equipment_from_any_character": False
    },
    "inventor-rust-recommended": {
        "goal": Goal.default,
        "episode_goal": 6,
        "levelsanity": True,
        "checks_per_chest": 1,
        "checks_per_shop": 1,
        "checks_per_trade": 0,
        "split_dice": False,
        "dice_shards_per_die": 0,
        "spare_dice_shards": 0,
        "episode_progression": EpisodeProgression.default,
        "shop_selection": ShopSelection.default,
        "skip_cutscenes": True,
        "equipment_availability": EquipmentAvailability.default,
        "warrior_2_disable_curse": False,
        "warrior_3_remove_hp_decrease_on_level": False,
        "inventor_3_remove_rust": False,
        "inventor_3_start_with_grindstone": True,
        "witch_start_with_harvest_scythe": False,
        "upgrade_equipment": UpgradeEquipment.default,
        "release_episodes_when_completed": True,
        "character": {"Inventor"},
        "randomize_gadgets": RandomizeGadgets.option_filler_only,
        "excluded_equipment": ExcludedEquipment.default,
        "remove_checks_when_sent": False,
        "use_equipment_from_any_character": False
    }
}