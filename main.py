import pygame, random, math, json, os

# RNG Tower Defense - repaired full version
pygame.init()
WIDTH, HEIGHT, MAP_W = 1000, 720, 720
# Fullscreen display using a fixed 1000x720 virtual canvas scaled to the monitor.
FULLSCREEN = True
DISPLAY_FLAGS = pygame.SCALED | pygame.FULLSCREEN if FULLSCREEN else 0
screen = pygame.display.set_mode((WIDTH, HEIGHT), DISPLAY_FLAGS)
pygame.display.set_caption('RNG Tower Defense - Extended')
clock = pygame.time.Clock()
FONT = pygame.font.SysFont('arial', 17)
SMALL = pygame.font.SysFont('arial', 13)
BIG = pygame.font.SysFont('arial', 28, bold=True)

BG=(14,18,28); PANEL=(23,29,42); PANEL2=(34,42,58); WHITE=(235,240,250)
GOLD=(255,207,65); GREEN=(75,210,125); RED=(235,75,80); CYAN=(70,205,240)
RARITIES=['Common','Uncommon','Rare','Super','Epic','Ultra','Legendary','Mythic','Ancient','Divine','Celestial','Void','Omega','Infinity','Deep Dark']
DATA={
 'Common':dict(chance=42,damage=12,range=115,rate=1.0,color=(175,185,195)),
 'Uncommon':dict(chance=23,damage=18,range=128,rate=1.15,color=(80,220,120)),
 'Rare':dict(chance=15,damage=26,range=145,rate=1.3,color=(65,145,255)),
 'Super':dict(chance=8,damage=38,range=158,rate=1.5,color=(45,225,220)),
 'Epic':dict(chance=5,damage=55,range=175,rate=1.7,color=(185,80,255)),
 'Ultra':dict(chance=3,damage=78,range=190,rate=1.9,color=(255,100,70)),
 'Legendary':dict(chance=1.5,damage=110,range=210,rate=2.2,color=(255,185,55)),
 'Mythic':dict(chance=1,damage=155,range=235,rate=2.5,color=(255,65,190)),
 'Ancient':dict(chance=.6,damage=220,range=255,rate=2.8,color=(165,245,255)),
 'Divine':dict(chance=.35,damage=310,range=275,rate=3.1,color=(255,255,130)),
 'Celestial':dict(chance=.25,damage=430,range=295,rate=3.4,color=(255,225,255)),
 'Void':dict(chance=.15,damage=600,range=315,rate=3.7,color=(130,65,210)),
 'Omega':dict(chance=.1,damage=850,range=335,rate=4.0,color=(255,90,30)),
 'Infinity':dict(chance=.05,damage=1200,range=360,rate=4.5,color=(255,255,255)),
 'Deep Dark':dict(chance=.0005,damage=5000,range=410,rate=5.0,color=(185,65,255))}
# Each rarity has multiple unit variants. Modifiers are applied when the tower is placed.
UNIT_POOL={
 'Common':[('Basic Turret',1.0,1.0,1.0),('Rapid Shooter',.65,.85,1.65),('Guard Cannon',1.35,.9,.75),('Mini Gun',.55,.82,2.0),('Burst Turret',.85,1.0,1.35),('Shortbow',.9,1.05,1.15)],
 'Uncommon':[('Uncommon Turret',1.0,1.0,1.0),('Sniper',2.5,1.65,.48),('Frost Archer',.85,1.15,.85),('Double Shot',.7,.95,1.35),('Mortar',1.8,1.15,.62),('Medic Beacon',.45,1.25,.8)],
 'Rare':[('Poison Mage',1.15,1.0,.9),('Tesla',.8,1.05,1.0),('Shadow Cannon',1.65,1.2,.65),('Gatling',.7,.9,1.85),('Crystal Beam',1.25,1.45,1.1),('Trap Launcher',1.4,1.05,.9)],
 'Super':[('Flame Spitter',1.1,1.0,1.0),('Rocket Launcher',1.7,1.05,.65),('Laser',.8,1.35,1.4),('Plasma Mortar',1.8,1.2,.65),('Chain Lightning',1.0,1.35,1.1),('Sonic Pulse',1.35,1.3,.95)],
 'Epic':[('Storm Caster',1.25,1.1,1.0),('Bombardier',2.0,1.25,.6),('Twin Blaster',.75,.95,1.6),('Flak Battery',1.5,1.35,.9),('Prism Cannon',1.4,1.55,1.05),('Siege Engine',2.2,1.25,.6)],
 'Ultra':[('Inferno',1.5,1.15,.85),('Railgun',2.5,1.6,.5),('Arc Turret',.9,1.1,1.25),('Sun Lance',2.2,1.6,.75),('Overclocked Core',1.2,1.2,1.8),('Meteor Silo',2.4,1.35,.65)],
 'Legendary':[('Solar Knight',1.4,1.15,1.0),('Storm Lord',1.1,1.3,1.1),('Piercer',2.2,1.5,.6),('Phoenix Battery',1.8,1.25,.9),('Aegis Guardian',1.1,1.5,1.0),('Nova Artillery',2.6,1.4,.6)],
 'Mythic':[('Void Reaper',1.7,1.2,.85),('Galaxy Mage',1.2,1.4,1.0),('Titan Cannon',2.4,1.25,.65),('Chrono Turret',1.4,1.6,1.0),('Worldbreaker',2.8,1.4,.6),('Nebula Forge',1.6,1.35,1.1)],
 'Ancient':[('Elder Dragon',1.8,1.25,.8),('Time Keeper',1.25,1.5,1.1),('Rune Sniper',2.6,1.65,.55),('Leviathan Core',2.3,1.45,.75),('Ancient Sentinel',1.6,1.55,1.0)],
 'Divine':[('Seraph',1.6,1.4,1.0),('Judgement',2.3,1.25,.7),('Light Weaver',1.2,1.6,1.15),('Heavenfall',2.5,1.5,.7),('Divine Shield Node',1.1,1.7,1.0)],
 'Celestial':[('Star Breaker',2.0,1.5,.75),('Comet Rain',1.35,1.35,1.0),('Astral Sniper',2.8,1.75,.55),('Supernova Array',2.4,1.6,.7),('Starlight Engine',1.5,1.8,1.1)],
 'Void':[('Void Reaper',2.2,1.5,.75),('Black Hole',1.5,1.6,.85),('Dark Matter',2.6,1.25,.6),('Rift Devourer',2.8,1.5,.65),('Entropy Cannon',2.0,1.7,.8)],
 'Omega':[('Omega Cannon',2.5,1.6,.7),('World Ender',3.0,1.35,.55),('Overdrive',1.5,1.35,1.4),('Omega Singularity',2.8,1.8,.7),('Reality Breaker',3.4,1.5,.5)],
 'Infinity':[('Infinity Core',3.0,1.8,.7),('Time Breaker',2.0,1.75,1.0),('God Slayer',3.2,1.45,.55),('Omniverse Cannon',3.6,1.9,.55),('Absolute Zero',2.5,1.8,.75)],
 'Deep Dark':[('Dark Knight',3.5,1.45,.333),('Abyss Warden',3.2,1.7,.65),('Void Monarch',4.0,1.9,.55)]}
MAPS={
 'Green Valley':{'rank':'Easy','enemy_mult':0.82,'path':[(0,170),(170,170),(170,390),(360,390),(360,140),(545,140),(545,500),(720,500)],'ground':(30,78,48),'road':((105,80,52),(170,140,100))},
 'Frozen Kingdom':{'rank':'Medium','enemy_mult':1.30,'path':[(0,220),(160,220),(160,120),(340,120),(340,440),(520,440),(520,250),(720,250)],'ground':(120,170,195),'road':((80,115,140),(180,215,230))},
 'Volcanic Lands':{'rank':'Hard','enemy_mult':1.75,'path':[(0,150),(180,150),(180,500),(390,500),(390,230),(560,230),(560,570),(720,570)],'ground':(65,32,28),'road':((90,48,38),(175,95,65))},
 'Void Realm':{'rank':'Super Hard','enemy_mult':2.35,'path':[(0,490),(155,490),(155,200),(350,200),(350,560),(535,560),(535,120),(720,120)],'ground':(32,25,55),'road':((55,40,80),(130,100,155))},
 'Ultra Hard':{'rank':'Ultra Hard','enemy_mult':2.50,'path':[(0,120),(150,120),(150,570),(310,570),(310,170),(470,170),(470,520),(620,520),(620,270),(720,270)],'ground':(18,10,26),'road':((45,25,55),(115,75,140))}}
selected_map='Green Valley'
PATH=MAPS[selected_map]['path']
map_enemy_mult=MAPS[selected_map]['enemy_mult']
map_select_buttons=[pygame.Rect(205,198+i*72,590,60) for i in range(5)]
map_select_start=pygame.Rect(205,570,285,48)
map_select_back=pygame.Rect(510,570,285,48)
map_menu_selection='Green Valley'
SAVE_FILE='rng_td_save.json'  # legacy filename
SAVE_SLOTS=5
# Keep saves beside the game script, regardless of the launch working directory.
SAVE_DIR=os.path.dirname(os.path.abspath(__file__))
MAX_TOWERS=20
current_slot=1
slot_mode=None
slot_buttons=[pygame.Rect(300,235+i*62,400,48) for i in range(SAVE_SLOTS)]
slot_back=pygame.Rect(400,600,200,48)
def slot_filename(slot): return os.path.join(SAVE_DIR, f'rng_td_save_slot_{slot}.json')
DIFFICULTIES={'Normal':0.00,'Medium':0.25,'Hard':0.50,'Super Hard':0.75}
difficulty='Normal'
def difficulty_bonus(): return DIFFICULTIES.get(difficulty,0.0)
def difficulty_scale(): return (1.0+difficulty_bonus())*map_enemy_mult
money=300; base_hp=25; wave=0; kills=0
inventory={r:0 for r in RARITIES}; towers=[]; enemies=[]; bullets=[]; particles=[]; selected=None
msg='Roll a tower, then click grass to place it!'; msg_time=4
wave_active=False; to_spawn=0; spawn_timer=0; boss_wave=False; game_over=False
roll_cost=50; damage_bonus=0; shop_level=0; roll_anim=0; roll_result='Common'; roll_final='Common'; roll_tick=0
permanent_luck=0.0; dpd_luck=0.0; deep_dark_essence=0; dk_upgrade_level=0; dd_ascensions={'Dark Knight':0,'Abyss Warden':0,'Void Monarch':0}; ultra_unit_unlocked=False; eclipse_fusion_tokens=0; eclipse_upgrade_level=0; booster_luck=0.0; booster_rolls_left=0
BOOSTER_TYPES=['Damage Beacon','Speed Beacon','Range Beacon','Luck Beacon','Gold Beacon']
BOOSTER_COLORS={'Damage Beacon':(255,105,80),'Speed Beacon':(80,220,255),'Range Beacon':(255,210,90),'Luck Beacon':(190,110,255),'Gold Beacon':(255,190,60)}
booster_inventory={name:0 for name in BOOSTER_TYPES}; booster_towers=[]; selected_booster=None; pending_boosters=[]; MAX_BOOSTERS=5
pending_towers=[]; delete_mode=False; cutscene_timer=0; cutscene_title=''; cutscene_color=GOLD
craters=[]; eclipse_effects=[]
roll_btn=pygame.Rect(18,17,142,44); wave_btn=pygame.Rect(174,17,160,44)
skip_wave_btn=pygame.Rect(680,16,125,48)
panel=pygame.Rect(735,92,250,606)
delete_mode_btn=pygame.Rect(755,505,102,24); merge_btn=pygame.Rect(865,505,100,24)
merge_all_btn=pygame.Rect(755,533,102,24); roll_max_btn=pygame.Rect(865,533,100,24)
sell_btn=pygame.Rect(755,561,102,24); upgrade_damage_btn=pygame.Rect(865,561,100,24)
discount_btn=pygame.Rect(755,589,102,24); save_btn=pygame.Rect(865,589,100,24)
cash_roll_btn=pygame.Rect(820,14,165,52)
speed_btn=pygame.Rect(755,686,210,26)
game_speed=1
speed_levels=[1,2,3]
booster_roll_btn=pygame.Rect(755,608,210,24); sacrifice_btn=pygame.Rect(18,620,320,26); buy_luck_btn=pygame.Rect(755,650,210,24); buy_dpd_luck_btn=pygame.Rect(18,652,320,26)
# Main menu buttons and state
state='menu'
dk_upgrade_level=0
ascension_target='Dark Knight'
dk_upgrade_menu_btn=pygame.Rect(18,684,320,26)
eclipse_upgrade_menu_btn=pygame.Rect(350,684,300,26)
eclipse_upgrade_back_btn=pygame.Rect(350,610,300,48)
eclipse_upgrade_buy_btn=pygame.Rect(350,535,300,52)
dk_upgrade_back_btn=pygame.Rect(350,610,300,48)
dk_upgrade_buy_btn=pygame.Rect(350,530,300,56)
dd_fusion_btn=pygame.Rect(350,478,300,44)
menu_continue=pygame.Rect(350,220,300,52)
menu_new=pygame.Rect(350,282,300,52)
menu_slots=pygame.Rect(350,344,300,52)
menu_maps=pygame.Rect(350,406,300,52)
map_info_back=pygame.Rect(410,610,180,48)
menu_exit=pygame.Rect(350,468,300,52)
menu_difficulty=pygame.Rect(350,540,300,48)
slot_selected=1
slot_save_action=pygame.Rect(300,430,190,54)
slot_load_action=pygame.Rect(510,430,190,54)
slot_action_back=pygame.Rect(400,510,200,48)
difficulty_order=list(DIFFICULTIES)

def say(text,duration=3.5):
    global msg,msg_time
    msg=str(text); msg_time=duration

def draw_text(text,x,y,color=WHITE,font=FONT):
    screen.blit(font.render(str(text),True,color),(int(x),int(y)))

def save_game(slot=None):
    global current_slot
    slot=slot or current_slot
    if not isinstance(slot, int) or slot < 1 or slot > SAVE_SLOTS:
        say('Invalid save slot!'); return False
    current_slot=slot
    filename=slot_filename(slot)
    data={'money':money,'base_hp':base_hp,'wave':wave,'kills':kills,'inventory':inventory,'difficulty':difficulty,'map':selected_map,
          'damage_bonus':damage_bonus,'shop_level':shop_level,'roll_cost':roll_cost,
          'permanent_luck':permanent_luck,'dpd_luck':dpd_luck,'deep_dark_essence':deep_dark_essence,'dk_upgrade_level':dk_upgrade_level,'dd_ascensions':dd_ascensions,'ultra_unit_unlocked':ultra_unit_unlocked,'eclipse_fusion_tokens':eclipse_fusion_tokens,'eclipse_upgrade_level':eclipse_upgrade_level,
          'placed_towers':[{'x':t.x,'y':t.y,'rarity':t.rarity,'unit':t.unit_name} for t in towers],
          'booster_inventory':booster_inventory, 'placed_boosters':[{'x':b.x,'y':b.y,'type':b.kind} for b in booster_towers]}
    try:
        with open(filename,'w',encoding='utf8') as f: json.dump(data,f,indent=2)
        say(f'Game saved to Slot {slot}!')
        return True
    except OSError as exc: say(f'Save failed: {exc}'); return False

def load_game(slot=None):
    global money,base_hp,wave,kills,damage_bonus,shop_level,roll_cost,pending_towers,pending_boosters,difficulty,current_slot,permanent_luck,dpd_luck,deep_dark_essence,dk_upgrade_level,dd_ascensions,ultra_unit_unlocked,eclipse_fusion_tokens,eclipse_upgrade_level,selected_map,PATH,map_enemy_mult
    slot=slot or current_slot
    if not isinstance(slot, int) or slot < 1 or slot > SAVE_SLOTS:
        say('Invalid save slot!'); return False
    filename=slot_filename(slot)
    if not os.path.isfile(filename): say(f'Slot {slot} is empty!'); return False
    try:
        with open(filename,'r',encoding='utf8') as f: d=json.load(f)
        if not isinstance(d,dict): raise ValueError('Save data is not an object')
        money=max(0,int(d.get('money',money))); base_hp=max(0,int(d.get('base_hp',base_hp))); difficulty=d.get('difficulty',difficulty) if d.get('difficulty',difficulty) in DIFFICULTIES else 'Normal'
        selected_map=d.get('map',selected_map) if d.get('map',selected_map) in MAPS else selected_map; PATH=MAPS[selected_map]['path']; map_enemy_mult=MAPS[selected_map]['enemy_mult']
        wave=max(0,int(d.get('wave',wave))); kills=max(0,int(d.get('kills',kills)))
        inventory.clear(); inventory.update({r:0 for r in RARITIES})
        inv=d.get('inventory',{})
        if isinstance(inv,dict):
            for r in RARITIES:
                value=inv.get(r,0)
                if isinstance(value,int) and not isinstance(value,bool) and value>=0: inventory[r]=value
        damage_bonus=max(0,int(d.get('damage_bonus',0))); shop_level=max(0,int(d.get('shop_level',0)))
        roll_cost=max(25,int(d.get('roll_cost',50)))
        permanent_luck=max(0.0,min(1.0,float(d.get('permanent_luck',0.0))))
        dpd_luck=max(0.0,min(1.0,float(d.get('dpd_luck',d.get('dk_luck',0.0)))))
        deep_dark_essence=max(0,int(d.get('deep_dark_essence',d.get('dark_essence',0)))); dk_upgrade_level=max(0,min(5,int(d.get('dk_upgrade_level',0)))); dd_ascensions={n:max(0,min(5,int(d.get('dd_ascensions',{}).get(n, dk_upgrade_level if n=='Dark Knight' else 0)))) for n in ('Dark Knight','Abyss Warden','Void Monarch')}; ultra_unit_unlocked=bool(d.get('ultra_unit_unlocked',False)); eclipse_fusion_tokens=max(0,int(d.get('eclipse_fusion_tokens',0))); eclipse_upgrade_level=max(0,min(5,int(d.get('eclipse_upgrade_level',0))));
        if ultra_unit_unlocked and not any(v[0]=='Eclipse Sovereign' for v in UNIT_POOL['Deep Dark']): UNIT_POOL['Deep Dark'].append(('Eclipse Sovereign',6.0,2.2,.45))
        saved=d.get('placed_towers',[])
        pending_towers=saved if isinstance(saved,list) else []
        booster_inventory.clear(); booster_inventory.update({name:0 for name in BOOSTER_TYPES})
        bi=d.get('booster_inventory',{})
        if isinstance(bi,dict):
            for name in BOOSTER_TYPES:
                val=bi.get(name,0)
                if isinstance(val,int) and not isinstance(val,bool) and val>=0: booster_inventory[name]=val
        pending_boosters=d.get('placed_boosters',[]) if isinstance(d.get('placed_boosters',[]),list) else []
        current_slot=slot
        return True
    except (OSError,ValueError,TypeError,KeyError): say(f'Slot {slot} could not be loaded.'); return False
# Startup does not auto-load a slot; player chooses from the menu.

def current_luck():
    placed_luck=sum(0.05 for b in booster_towers if b.kind=='Luck Beacon')
    return min(1.5, permanent_luck + booster_luck + placed_luck)

def rarity_weights_with_luck():
    # Luck boosts rarer tiers progressively, while keeping Dark Knight's
    # separate Infinity-variant bonus as well.
    luck=current_luck()
    return [DATA[r]['chance'] * (1.0 + luck * i) for i, r in enumerate(RARITIES)]

def consume_booster_roll():
    global booster_rolls_left, booster_luck
    if booster_rolls_left>0:
        booster_rolls_left-=1
        if booster_rolls_left<=0: booster_luck=0.0

def roll_one(animate=True):
    global money,selected,roll_anim,roll_final,roll_result,roll_tick
    if money<roll_cost: say(f'Need {roll_cost} gold to roll!'); return False
    money-=roll_cost
    rarity=random.choices(RARITIES,weights=rarity_weights_with_luck(),k=1)[0]
    inventory[rarity]+=1; selected=rarity; consume_booster_roll()
    if animate:
        roll_final=rarity; roll_result=random.choice(RARITIES); roll_anim=1.0; roll_tick=0
        say('Rolling...',1.2)
    return True

def roll_max():
    global money,selected,roll_anim,roll_final,roll_result,roll_tick
    count=money//roll_cost
    if count<=0: say(f'Need at least {roll_cost} gold to roll!'); return
    cost=count*roll_cost; money-=cost
    results=[]
    for _ in range(count):
        results.append(random.choices(RARITIES,weights=rarity_weights_with_luck(),k=1)[0])
        consume_booster_roll()
    for r in results: inventory[r]+=1
    selected=results[-1]
    roll_final=selected; roll_result=random.choice(RARITIES); roll_anim=1.0; roll_tick=0
    say(f'ROLL MAX: {count} rolls, spent {cost} gold!')

def roll_booster():
    global money, selected_booster
    cost=500
    if money<cost:
        say('Booster Roll costs 500 gold!'); return
    money-=cost
    name=random.choice(BOOSTER_TYPES)
    booster_inventory[name]+=1
    selected_booster=name
    say(f'BOOSTER ROLL: {name}! Added to Booster Table. Select it and place it on the map. (Limit {MAX_BOOSTERS})')

def buy_luck():
    global money, permanent_luck
    cost=1000; increase=0.05
    if permanent_luck>=1.0:
        say('Permanent luck is already maxed at +100%!'); return
    if money<cost:
        say('Luck upgrade costs 1,000 gold!'); return
    money-=cost; permanent_luck=min(1.0,permanent_luck+increase)
    say(f'LUCK: +{int(permanent_luck*100)}% (boosts rarity rolls)!')

def sacrifice_infinity():
    global deep_dark_essence
    if inventory.get('Infinity',0)<3:
        say('Sacrifice requires 3 Infinity towers in your inventory!'); return
    inventory['Infinity']-=3
    deep_dark_essence+=1
    say('Sacrifice complete: +1 Deep Dark Essence!')

def buy_dpd_luck():
    global deep_dark_essence, dpd_luck
    if dpd_luck>=1.0:
        say('Deep Dark Luck is maxed at +100%!'); return
    if deep_dark_essence<1:
        say('Deep Dark Luck upgrade costs 1 Deep Dark Essence!'); return
    deep_dark_essence-=1
    dpd_luck=min(1.0,dpd_luck+0.05)
    say(f'DPD LUCK upgraded to +{int(dpd_luck*100)}%!')

def upgrade_dark_knight(unit_name='Dark Knight'):
    global deep_dark_essence,dk_upgrade_level,dd_ascensions
    if unit_name not in dd_ascensions: return
    level=dd_ascensions[unit_name]
    if level>=5:
        say(f'{unit_name} is fully ascended!'); return
    cost=10
    if deep_dark_essence<cost:
        say('Ascension costs 10 Deep Dark Essence!'); return
    deep_dark_essence-=cost; dd_ascensions[unit_name]=level+1
    dk_upgrade_level=dd_ascensions['Dark Knight']
    for tower in towers:
        if tower.unit_name==unit_name:
            base_damage=DATA['Deep Dark']['damage']*tower.damage_mult
            tower.damage=int(base_damage*(1.5**min(dd_ascensions[unit_name],4)))
    if level+1==5: say(f'{unit_name} FINAL ASCENSION: new ability unlocked!')
    else: say(f'{unit_name} ASCENSION {level+1}/5: damage x{1.5**(level+1):.2f}!')

def fuse_deep_dark_ascensions():
    global ultra_unit_unlocked, selected, eclipse_fusion_tokens, state
    unit_names=('Dark Knight','Abyss Warden','Void Monarch')
    if not all(dd_ascensions.get(n,0)>=5 for n in unit_names):
        say('All 3 Deep Dark units need Ascension 5!'); return False
    if ultra_unit_unlocked:
        say('Ultra unit fusion is already unlocked!'); return False
    # Fusion consumes all three fully ascended towers and replaces them with Eclipse Sovereign.
    placed={name:next((t for t in towers if t.unit_name==name),None) for name in unit_names}
    if any(t is None for t in placed.values()):
        say('Place Dark Knight, Abyss Warden and Void Monarch on the map before fusion!'); return False
    dark_knight=placed['Dark Knight']
    spawn_x,spawn_y=dark_knight.x,dark_knight.y
    for name in unit_names:
        tower=placed[name]
        if tower in towers: towers.remove(tower)
    if not any(v[0]=='Eclipse Sovereign' for v in UNIT_POOL['Deep Dark']):
        UNIT_POOL['Deep Dark'].append(('Eclipse Sovereign',6.0,2.2,.45))
    try:
        eclipse=Tower(spawn_x,spawn_y,'Deep Dark','Eclipse Sovereign')
    except (ValueError,IndexError):
        # If the unit constructor unexpectedly fails, restore consumed towers.
        towers.extend([placed[n] for n in unit_names])
        say('Fusion failed: could not create Eclipse Sovereign. Your three towers were restored!'); return False
    ultra_unit_unlocked=True
    eclipse_upgrade_level=0
    eclipse_fusion_tokens=0
    towers.append(eclipse)
    selected=None
    state='eclipse_upgrade'
    say('FUSION COMPLETE! All 3 Deep Dark towers were consumed — ECLIPSE SOVEREIGN HAS APPEARED!')
    return True

ECLIPSE_UPGRADES=[
    ('Awakening',5000,1.50),('Shadow Legs',12000,1.75),('Void Arms',25000,2.00),
    ('Eclipse Ascension',50000,2.50),('Sovereign Absolute',100000,3.50)
]
def buy_eclipse_upgrade():
    global money,eclipse_upgrade_level
    if not ultra_unit_unlocked or not any(t.unit_name=='Eclipse Sovereign' for t in towers):
        say('Eclipse Sovereign must be fused and placed first!'); return
    if eclipse_upgrade_level>=5: say('Eclipse Sovereign is already at maximum evolution!'); return
    name,cost,mult=ECLIPSE_UPGRADES[eclipse_upgrade_level]
    if money<cost: say(f'{name} costs {cost} gold!'); return
    money-=cost; eclipse_upgrade_level+=1
    for t in towers:
        if t.unit_name=='Eclipse Sovereign':
            t.damage=int(t.data['damage']*t.damage_mult*mult)
            t.eclipse_upgrade_level=eclipse_upgrade_level
    say(f'ECLIPSE EVOLUTION {eclipse_upgrade_level}/5: {name} unlocked!')

def draw_eclipse_upgrade_menu():
    overlay=pygame.Surface((WIDTH,HEIGHT),pygame.SRCALPHA); overlay.fill((5,2,18,232)); screen.blit(overlay,(0,0))
    title=BIG.render('ECLIPSE SOVEREIGN — EVOLUTION',True,(205,100,255)); screen.blit(title,title.get_rect(center=(WIDTH//2,115)))
    names=['Awakening','Shadow Legs','Void Arms','Eclipse Ascension','Sovereign Absolute']
    descriptions=['Core awakening: stronger aura','Unlocks animated legs','Unlocks armored arms','Unlocks cosmic wings and extra halos','Unlocks ULTRA ability: Sovereign Rupture']
    for i,(name,cost,mult) in enumerate(ECLIPSE_UPGRADES):
        y=190+i*68; owned=i<eclipse_upgrade_level
        col=(145,65,210) if owned else (45,32,62)
        pygame.draw.rect(screen,col,pygame.Rect(205,y,600,54),border_radius=9)
        pygame.draw.rect(screen,(220,160,255) if owned else (105,75,135),pygame.Rect(205,y,600,54),2,border_radius=9)
        draw_text(f'{i+1}. {name}  '+('UNLOCKED' if owned else f'{cost:,} GOLD'),220,y+7,(240,215,255),FONT)
        draw_text(descriptions[i],220,y+31,(190,170,220),SMALL)
    next_cost=ECLIPSE_UPGRADES[eclipse_upgrade_level][1] if eclipse_upgrade_level<5 else 0
    pygame.draw.rect(screen,(100,45,155) if eclipse_upgrade_level<5 else (40,40,50),eclipse_upgrade_buy_btn,border_radius=10)
    pygame.draw.rect(screen,(220,175,255),eclipse_upgrade_buy_btn,2,border_radius=10)
    label=f'BUY EVOLUTION {eclipse_upgrade_level+1} ({next_cost:,} GOLD)' if eclipse_upgrade_level<5 else 'MAX EVOLUTION — ULTRA UNLOCKED'
    txt=FONT.render(label,True,WHITE); screen.blit(txt,txt.get_rect(center=eclipse_upgrade_buy_btn.center))
    pygame.draw.rect(screen,(45,70,105),eclipse_upgrade_back_btn,border_radius=10); pygame.draw.rect(screen,(220,175,255),eclipse_upgrade_back_btn,2,border_radius=10)
    txt=FONT.render('BACK TO GAME',True,WHITE); screen.blit(txt,txt.get_rect(center=eclipse_upgrade_back_btn.center))
    pygame.display.flip()

def draw_dark_knight_upgrade_menu():
    overlay=pygame.Surface((WIDTH,HEIGHT),pygame.SRCALPHA); overlay.fill((5,3,15,225)); screen.blit(overlay,(0,0))
    title=BIG.render('DEEP DARK — ASCENSIONS',True,(205,100,255)); screen.blit(title,title.get_rect(center=(WIDTH//2,125)))
    draw_text(f'DEEP DARK ESSENCE: {deep_dark_essence}',410,165,(225,190,255),FONT)
    unit_names=('Dark Knight','Abyss Warden','Void Monarch')
    for i,name in enumerate(unit_names):
        level=dd_ascensions[name]; y=225+i*78
        draw_text(('▶ ' if name==ascension_target else '')+f'{name}: {level}/5',270,y,(225,190,255),FONT)
        for n in range(5):
            x=475+n*48; col=(90,35,130) if n<level else (35,30,45)
            pygame.draw.rect(screen,col,pygame.Rect(x,y-4,38,32),border_radius=6)
            pygame.draw.rect(screen,(205,110,255) if n<level else (100,100,120),pygame.Rect(x,y-4,38,32),2,border_radius=6)
            draw_text(str(n+1),x+13,y+4,(245,220,255),SMALL)
    draw_text('Each level: +50% damage | Level 5 unlocks a unique final ability',240,455,(220,200,255),SMALL)
    pygame.draw.rect(screen,(105,40,150),dk_upgrade_buy_btn,border_radius=10); pygame.draw.rect(screen,(220,175,255),dk_upgrade_buy_btn,2,border_radius=10)
    txt=FONT.render(f'ASCEND {ascension_target.upper()} (10 ESS)',True,WHITE); screen.blit(txt,txt.get_rect(center=dk_upgrade_buy_btn.center))
    fuse_rect=dd_fusion_btn
    ascended=all(dd_ascensions[n]>=5 for n in unit_names)
    placed=all(any(t.unit_name==n for t in towers) for n in unit_names)
    ready=ascended and placed and not ultra_unit_unlocked
    pygame.draw.rect(screen,(100,70,150) if ready else (45,40,55),fuse_rect,border_radius=10); pygame.draw.rect(screen,(220,180,255) if ready else (100,100,120),fuse_rect,2,border_radius=10)
    if ready: fusion_label='FUSE 3 TOWERS → ECLIPSE SOVEREIGN'
    elif ultra_unit_unlocked: fusion_label='FUSION COMPLETE'
    elif not ascended: fusion_label='FUSION LOCKED: ASCEND ALL 3 TO 5'
    else: fusion_label='FUSION LOCKED: PLACE ALL 3 TOWERS'
    txt=SMALL.render(fusion_label,True,WHITE); screen.blit(txt,txt.get_rect(center=fuse_rect.center))
    pygame.draw.rect(screen,(45,70,105),dk_upgrade_back_btn,border_radius=10); pygame.draw.rect(screen,(220,175,255),dk_upgrade_back_btn,2,border_radius=10)
    txt=FONT.render('BACK TO GAME',True,WHITE); screen.blit(txt,txt.get_rect(center=dk_upgrade_back_btn.center))
    pygame.display.flip()

def cash_farm_roll():
    global money
    cost=200
    if money<cost:
        say('Cash Farm Roll costs 200 gold!'); return
    money-=cost
    tiers=['SMALL WIN','MEDIUM WIN','BIG WIN','MEGA WIN','JACKPOT','SMALL LOSS','MEDIUM LOSS','BIG LOSS','DISASTER']
    # Jackpot is 3%; the remaining 1.2% is distributed evenly across the four regular wins.
    weights=[17.2,20.3,12.8,8.6,3.0,15.0,13.0,10.0,0.1]
    tier=random.choices(tiers,weights=weights,k=1)[0]
    amounts={
        'SMALL WIN':250,
        'MEDIUM WIN':1_500,
        'BIG WIN':2_000,
        'MEGA WIN':2_500,
        'JACKPOT':20_000,
        'SMALL LOSS':2_500,
        'MEDIUM LOSS':15_000,
        'BIG LOSS':20_000,
        'DISASTER':0,
    }
    wave_factor=1.0+max(0,wave)*0.08+(max(0,wave)**2)*0.003
    amount=amounts[tier]
    # Jackpot is fixed at 20,000; Disaster removes all remaining gold after the roll fee.
    if tier=='JACKPOT':
        money+=amount
        say(f'CASH FARM: JACKPOT! +{amount:,} GOLD!')
    elif tier in ('SMALL WIN','MEDIUM WIN','BIG WIN','MEGA WIN'):
        reward=int(amount*wave_factor*difficulty_scale()*random.uniform(0.85,1.15))
        money+=reward
        say(f'CASH FARM: {tier}! +{reward:,} GOLD (roll fee: 200)')
    elif tier=='DISASTER':
        loss=money
        money=0
        say(f'CASH FARM: DISASTER! Lost all remaining gold: -{loss:,} (roll fee: 200)')
    else:
        loss=int(amount*wave_factor*difficulty_scale()*random.uniform(0.85,1.15))
        loss=min(loss,money)
        money-=loss
        say(f'CASH FARM: {tier}! -{loss:,} GOLD (roll fee: 200)')

def merge_once(rarity,scene=True):
    global selected,cutscene_timer,cutscene_title,cutscene_color
    # Absolute terminal-rarity guard: never consume the last tier, regardless of caller.
    terminal_rarity = RARITIES[-1]
    if not isinstance(rarity,str) or rarity not in RARITIES:
        if scene: say('Merge blocked: invalid rarity!')
        return False
    # Explicit, name-based hard lock: Deep Dark must never be consumed by merge.
    if rarity == 'Deep Dark':
        if scene: say('Deep Dark towers are permanently merge-locked!')
        return False
    idx=RARITIES.index(rarity)
    if idx >= len(RARITIES)-1 or rarity == terminal_rarity:
        if scene: say(f'{terminal_rarity} is the final rarity and cannot be merged!')
        return False
    # Merge only valid non-terminal rarities with enough inventory.
    if inventory.get(rarity,0) < 3: return False
    nxt=RARITIES[idx+1]
    # Deep Dark is fully merge-isolated: it cannot be consumed OR created by merging.
    if nxt == 'Deep Dark':
        if scene: say('Merge into Deep Dark is disabled! Deep Dark can only be obtained through rolls.')
        return False
    inventory[rarity]-=3
    inventory[nxt]+=1
    selected=nxt
    if scene:
        say(f'MERGED: 3 {rarity} -> 1 {nxt}!')
        cutscene_title=f'{nxt} UNLOCKED!' if idx>=3 else f'MERGE: {nxt}'
        cutscene_color=DATA[nxt]['color']; cutscene_timer=2.4
    return True

def merge():
    if selected not in RARITIES: say('Select a rarity first!'); return
    # Explicit UI-action guard for Deep Dark.
    if selected == 'Deep Dark':
        say('Deep Dark towers cannot be merged!'); return
    # Button-level guard uses the last tier, not a hardcoded name.
    if RARITIES.index(selected) == len(RARITIES)-1:
        say(f'{selected} is the final rarity and cannot be merged!')
        return
    if not merge_once(selected):
        say(f'Need 3 {selected} towers!')

def merge_all():
    global selected,cutscene_timer,cutscene_title,cutscene_color
    count=0
    # Iterate only through tiers before the final rarity; terminal tier is never consumed.
    mergeable_rarities = [r for r in RARITIES if r != 'Deep Dark' and r != RARITIES[-1]]
    for r in mergeable_rarities:
        while inventory[r]>=3:
            if not merge_once(r,False): break
            count+=1
    if count:
        highest=next((r for r in reversed(RARITIES) if inventory[r]),None)
        if highest:
            selected=highest; cutscene_title=f'{highest} UNLOCKED!'; cutscene_color=DATA[highest]['color']; cutscene_timer=2.4
        say(f'MERGE ALL: {count} merges complete!')
    else: say('No merges available (need 3 matching towers).')

def sell():
    global money
    if selected == 'Deep Dark': say('Deep Dark cannot be sold!'); return
    if selected not in RARITIES or inventory[selected]<=0: say('Select an owned tower to sell!'); return
    refund=1; inventory[selected]-=1; money+=refund
    say(f'Sold {selected} for {refund} gold!')

def buy_damage():
    global money,damage_bonus,shop_level
    cost=250+shop_level*200
    if money<cost: say(f'Damage upgrade costs {cost} gold!'); return
    money-=cost; damage_bonus+=5; shop_level+=1; say(f'Tower damage +5! Total bonus: +{damage_bonus}')

def buy_discount():
    global money,roll_cost
    if money<350: say('Discount costs 350 gold!'); return
    if roll_cost<=25: say('Roll price already at minimum!'); return
    money-=350; roll_cost=max(25,roll_cost-5); say(f'Roll price reduced to {roll_cost}!')

def seg_dist(px,py,ax,ay,bx,by):
    dx=bx-ax; dy=by-ay
    if dx==0 and dy==0: return math.hypot(px-ax,py-ay)
    t=max(0,min(1,((px-ax)*dx+(py-ay)*dy)/(dx*dx+dy*dy)))
    return math.hypot(px-(ax+t*dx),py-(ay+t*dy))

def on_path(x,y): return any(seg_dist(x,y,*PATH[i],*PATH[i+1])<36 for i in range(len(PATH)-1))
def can_place(x,y):
    return 25<x<MAP_W-25 and 100<y<HEIGHT-25 and not on_path(x,y) and all(math.hypot(t.x-x,t.y-y)>42 for t in towers) and all(math.hypot(b.x-x,b.y-y)>42 for b in booster_towers)

class BoosterTower:
    def __init__(self,x,y,kind):
        self.x=float(x); self.y=float(y); self.kind=kind; self.color=BOOSTER_COLORS[kind]; self.anim=0.0; self.radius=125
    def draw(self):
        self.anim+=0.016; p=(int(self.x),int(self.y)); col=self.color
        pulse=1+0.06*math.sin(self.anim*4)
        r=int(22*pulse)
        pygame.draw.circle(screen,(10,15,25),p,25)
        pygame.draw.circle(screen,col,p,r,3)
        pygame.draw.circle(screen,col,p,12,2)
        pygame.draw.polygon(screen,col,[(p[0],p[1]-15),(p[0]+12,p[1]),(p[0],p[1]+15),(p[0]-12,p[1])],2)
        pygame.draw.circle(screen,col,p,self.radius,1)
        draw_text(self.kind.replace(' Beacon',''),p[0]-27,p[1]-36,col,SMALL)

def booster_effects_for(tower):
    nearby=[b.kind for b in booster_towers if math.hypot(b.x-tower.x,b.y-tower.y)<=b.radius]
    return nearby

class Enemy:
    def __init__(self,boss=False):
        self.x,selfy=PATH[0]; self.y=selfy; self.idx=1; self.boss=boss
        scale=difficulty_scale()
        ultra_final = boss and selected_map=='Ultra Hard' and wave==100
        legacy_final = boss and wave==50 and selected_map!='Ultra Hard'
        if ultra_final:
            self.final_boss=True; self.maxhp=(1000000+wave*25000)*scale; self.speed=24+wave*.35; self.reward=50000*scale; self.radius=58
            self.boss_name='ULTRA FINAL BOSS'
        elif legacy_final:
            self.final_boss=True; self.maxhp=(120000+wave*5000)*scale; self.speed=29+wave*.7; self.reward=12000*scale; self.radius=46
            self.boss_name='FINAL BOSS'
        elif boss:
            self.final_boss=False; self.maxhp=(2200+wave*650)*scale; self.speed=34+wave*1.4; self.reward=(500+wave*45)*scale; self.radius=32
        else:
            self.final_boss=False; self.maxhp=(90+wave*28)*scale; self.speed=(60+wave*3)*scale; self.reward=(24+wave*2)*scale; self.radius=15
        self.maxhp=int(self.maxhp); self.reward=int(self.reward)
        self.hp=float(self.maxhp); self.frozen=0.0
        self.boss_style=(wave//5)%5 if boss else 0
        if boss and not hasattr(self,'boss_name'): self.boss_name='BOSS'
        self.boss_passive=('ALL PASSIVES' if self.final_boss else ('HASTE AURA' if wave==5 else random.choice(['HASTE AURA','REGEN','FRENZY','FORTIFIED'])) ) if boss else None
        self.passive_timer=0.0
        self.anim_clock=0.0
        self.base_speed=self.speed
    def update(self,dt):
        global base_hp, game_over, wave_active
        self.anim_clock+=dt
        if self.boss:
            if self.final_boss or self.boss_passive=='REGEN': self.hp=min(self.maxhp,self.hp+self.maxhp*0.012*dt)
            if (self.final_boss or self.boss_passive=='FRENZY') and self.hp<=self.maxhp*0.5: self.speed=self.base_speed*1.35
            else: self.speed=self.base_speed
        if self.frozen>0:
            self.frozen=max(0.0,self.frozen-dt)
            return True
        if self.idx>=len(PATH):
            if self.final_boss:
                base_hp=0
                game_over=True
                wave_active=False
                say('THE FINAL BOSS DESTROYED YOUR BASE!',8)
            else: base_hp-=5 if self.boss else 1
            return False
        tx,ty=PATH[self.idx]; dx=tx-self.x; dy=ty-self.y; dist=math.hypot(dx,dy)
        speed=self.speed
        if any(t.unit_name=='Time Breaker' and math.hypot(t.x-self.x,t.y-self.y)<=t.range for t in towers): speed*=0.7
        if not self.boss and any(b.boss and b.boss_passive=='HASTE AURA' and math.hypot(b.x-self.x,b.y-self.y)<=155 for b in enemies): speed*=1.2
        if dist<3: self.idx+=1
        elif dist: self.x+=dx/dist*speed*dt; self.y+=dy/dist*speed*dt
        return True
    def draw(self):
        p=(int(self.x),int(self.y)); col=(175,45,55)
        if self.boss:
            palettes=[(185,35,45),(125,55,210),(35,170,210),(220,115,30),(40,210,110)]
            col=palettes[self.boss_style]
            # Boss passive aura and distinctive silhouette vary by boss.
            if self.final_boss:
                pygame.draw.circle(screen,(255,185,70),p,155,2)  # Haste aura
                pygame.draw.circle(screen,(65,235,110),p,self.radius+13,3)  # Regen aura
                pygame.draw.circle(screen,(255,70,35),p,self.radius+18,3)  # Frenzy aura
                pygame.draw.circle(screen,(160,190,220),p,self.radius+22,5)  # Fortified aura
                pygame.draw.circle(screen,(190,70,255),p,205,2)  # Cooldown aura
            elif self.boss_passive=='HASTE AURA': pygame.draw.circle(screen,(255,185,70),p,155,2)
            elif self.boss_passive=='REGEN': pygame.draw.circle(screen,(65,235,110),p,self.radius+13,3)
            elif self.boss_passive=='FRENZY': pygame.draw.circle(screen,(255,70,35),p,self.radius+12,3)
            elif self.boss_passive=='FORTIFIED': pygame.draw.circle(screen,(160,190,220),p,self.radius+15,5)
            pygame.draw.circle(screen,(25,8,28),p,self.radius+9)
            pygame.draw.circle(screen,col,p,self.radius)
            # Enhanced boss visuals: layered armor plates, eye glow, crown accents, and animated energy ring.
            if self.final_boss:
                pulse=1.0+0.06*math.sin(self.anim_clock*3.5)
                pygame.draw.circle(screen,(8,4,20),p,int(self.radius*0.82),0)
                pygame.draw.circle(screen,(185,55,255),p,int(self.radius*0.82),4)
                pygame.draw.circle(screen,(245,215,255),p,int(self.radius*0.55),2)
                pygame.draw.polygon(screen,(225,180,255),[(p[0],p[1]-int(self.radius*1.35*pulse)),(p[0]+int(self.radius*.35),p[1]-self.radius),(p[0],p[1]-int(self.radius*.72)),(p[0]-int(self.radius*.35),p[1]-self.radius)],3)
                pygame.draw.line(screen,(255,100,240),(p[0]-self.radius*.65,p[1]-5),(p[0]+self.radius*.65,p[1]-5),5)
                pygame.draw.line(screen,(250,230,255),(p[0]-self.radius*.55,p[1]-5),(p[0]+self.radius*.55,p[1]-5),2)
                for side in (-1,1):
                    eye=(p[0]+side*int(self.radius*.25),p[1]-int(self.radius*.12))
                    pygame.draw.circle(screen,(255,65,220),eye,int(self.radius*.13))
                    pygame.draw.circle(screen,(255,235,255),eye,max(2,int(self.radius*.06)))
                pygame.draw.arc(screen,(185,45,255),(p[0]-self.radius*1.35,p[1]-self.radius*1.35,p[0]*0+2*self.radius*1.35,p[1]*0+2*self.radius*1.35),self.anim_clock*1.3,self.anim_clock*1.3+math.pi*1.5,5)
            else:
                # Regular bosses receive layered shoulder armor and a bright core.
                pygame.draw.circle(screen,(25,8,28),p,int(self.radius*.62),0)
                pygame.draw.circle(screen,(255,220,160),p,max(3,int(self.radius*.18)))
                for side in (-1,1): pygame.draw.polygon(screen,(20,12,30),[(p[0]+side*self.radius*.65,p[1]-self.radius*.25),(p[0]+side*self.radius*1.3,p[1]-self.radius*.5),(p[0]+side*self.radius*1.05,p[1]+self.radius*.35),(p[0]+side*self.radius*.4,p[1]+self.radius*.45)])
            if self.boss_style==0: # horned brute
                pygame.draw.polygon(screen,col,[(p[0]-12,p[1]-self.radius+8),(p[0]-self.radius-13,p[1]-self.radius-15),(p[0]-self.radius+5,p[1]-self.radius+2)])
                pygame.draw.polygon(screen,col,[(p[0]+12,p[1]-self.radius+8),(p[0]+self.radius+13,p[1]-self.radius-15),(p[0]+self.radius-5,p[1]-self.radius+2)])
            elif self.boss_style==1: # crystal boss
                pygame.draw.polygon(screen,(210,180,255),[(p[0],p[1]-self.radius-10),(p[0]+self.radius+6,p[1]),(p[0],p[1]+self.radius+10),(p[0]-self.radius-6,p[1])],3)
            elif self.boss_style==2: # icy crown
                pygame.draw.polygon(screen,(150,245,255),[(p[0]-18,p[1]-self.radius),(p[0]-12,p[1]-self.radius-16),(p[0],p[1]-self.radius-5),(p[0]+12,p[1]-self.radius-19),(p[0]+20,p[1]-self.radius)])
            elif self.boss_style==3: # molten spikes
                for side in (-1,1): pygame.draw.polygon(screen,(255,180,55),[(p[0]+side*10,p[1]-self.radius+8),(p[0]+side*26,p[1]-self.radius-16),(p[0]+side*20,p[1]-self.radius+15)])
            else: # emerald guardian
                pygame.draw.rect(screen,(120,255,185),(p[0]-self.radius//2,p[1]-self.radius//2,self.radius,self.radius),3)
            pygame.draw.circle(screen,GOLD,p,self.radius,3)
            # Additional layered boss armor and animated rune marks.
            pulse=1.0+0.08*math.sin(self.anim_clock*4.2)
            for side in (-1,1):
                shoulder=[(p[0]+side*int(self.radius*.55),p[1]-int(self.radius*.15)),
                         (p[0]+side*int(self.radius*1.05),p[1]-int(self.radius*.35)),
                         (p[0]+side*int(self.radius*.92),p[1]+int(self.radius*.35)),
                         (p[0]+side*int(self.radius*.48),p[1]+int(self.radius*.28))]
                pygame.draw.polygon(screen,(12,7,20),shoulder)
                pygame.draw.polygon(screen,col,shoulder,2)
                pygame.draw.line(screen,(245,220,255),
                    (p[0]+side*int(self.radius*.55),p[1]-int(self.radius*.1)),
                    (p[0]+side*int(self.radius*.9),p[1]+int(self.radius*.22)),2)
            pygame.draw.circle(screen,(255,225,255),p,max(3,int(self.radius*.09*pulse)))
            if self.final_boss:
                # Animated orbiting rune nodes make the final boss distinct and readable.
                for node in range(4):
                    ang=self.anim_clock*1.15+node*math.pi/2
                    n=(p[0]+math.cos(ang)*self.radius*1.65,p[1]+math.sin(ang)*self.radius*1.65)
                    pygame.draw.line(screen,(135,35,220),p,n,2)
                    pygame.draw.circle(screen,(10,3,22),n,8)
                    pygame.draw.circle(screen,(240,180,255),n,5)
                    pygame.draw.circle(screen,(255,245,255),n,2)
            draw_text(self.boss_name,self.x-45,self.y-self.radius-28,GOLD,SMALL)
            draw_text(self.boss_passive,self.x-42,self.y+self.radius+12,col,SMALL)
        else:
            style=(wave+self.idx+int(self.x//40))%5
            pygame.draw.circle(screen,(32,8,19),p,self.radius+8)
            if style==0:
                pygame.draw.polygon(screen,(115,28,42),[(p[0],p[1]-self.radius-4),(p[0]+self.radius+5,p[1]-3),(p[0]+self.radius-2,p[1]+self.radius),(p[0]-self.radius+2,p[1]+self.radius),(p[0]-self.radius-5,p[1]-3)])
            elif style==1:
                pygame.draw.rect(screen,(115,28,42),(p[0]-self.radius,p[1]-self.radius,self.radius*2,self.radius*2),border_radius=5)
            elif style==2:
                pygame.draw.polygon(screen,(115,28,42),[(p[0],p[1]-self.radius-4),(p[0]+self.radius+3,p[1]),(p[0],p[1]+self.radius+4),(p[0]-self.radius-3,p[1])])
            elif style==3:
                pygame.draw.circle(screen,(115,28,42),p,self.radius)
                for side in (-1,1): pygame.draw.polygon(screen,(145,40,55),[(p[0]+side*6,p[1]-self.radius+3),(p[0]+side*16,p[1]-self.radius-8),(p[0]+side*12,p[1]+2)])
            else:
                pygame.draw.polygon(screen,(115,28,42),[(p[0]-self.radius,p[1]-3),(p[0]-5,p[1]-self.radius-3),(p[0]+self.radius,p[1]-2),(p[0]+5,p[1]+self.radius),(p[0]-self.radius,p[1]+4)])
            pygame.draw.circle(screen,(235,75,90),p,self.radius,2)
            pygame.draw.circle(screen,(255,185,125),(p[0]-4,p[1]-3),3)
            pygame.draw.circle(screen,(255,185,125),(p[0]+4,p[1]-3),3)
        if self.frozen>0: pygame.draw.circle(screen,(150,235,255),p,self.radius+5,3)
        # Animated gait: alternating feet and a subtle body bob while moving.
        if not self.boss and self.frozen<=0:
            phase=self.anim_clock*11.0
            bob=int(math.sin(phase)*2)
            pygame.draw.ellipse(screen,(65,20,28),(p[0]-self.radius+2,p[1]+self.radius-1,8,5))
            pygame.draw.ellipse(screen,(65,20,28),(p[0]+self.radius-10,p[1]+self.radius-1,8,5))
            pygame.draw.circle(screen,(190,65,75),(p[0],p[1]+bob),self.radius-2,1)
            pygame.draw.circle(screen,(255,220,155),(p[0]-5,p[1]-4+bob),2)
            pygame.draw.circle(screen,(255,220,155),(p[0]+5,p[1]-4+bob),2)
        w=76 if self.boss else 38; ratio=max(0,self.hp/self.maxhp); bx=self.x-w/2; by=self.y-self.radius-11
        pygame.draw.rect(screen,(45,18,20),(bx,by,w,7)); pygame.draw.rect(screen,GREEN,(bx,by,w*ratio,7))

AOE_UNITS={'Mortar','Rocket Launcher','Plasma Mortar','Sonic Pulse','Bombardier','Flak Battery','Meteor Silo','Nova Artillery','Worldbreaker','Leviathan Core','Heavenfall','Supernova Array','Rift Devourer','Omega Singularity','Reality Breaker','Omniverse Cannon','Dark Knight','Eclipse Sovereign'}
INFINITY_PASSIVES={
 'Infinity Core':'CORE LINK: nearby towers +25% damage',
 'Time Breaker':'TIME DILATION: enemies slowed 30%',
 'God Slayer':'BOSS HUNTER: 3x damage to bosses',
 'Omniverse Cannon':'OMNI BLAST: wide splash damage',
 'Absolute Zero':'ABSOLUTE ZERO: freezes for 1.0s',
 'Dark Knight':'SOUL CRATER: sword crater damages enemies',
}

class Crater:
    def __init__(self,x,y,damage,radius=74,duration=3.0):
        self.x=x; self.y=y; self.damage=damage; self.radius=radius; self.life=duration; self.tick=0
    def update(self,dt):
        self.life-=dt; self.tick-=dt
        if self.tick<=0:
            for e in enemies:
                if math.hypot(e.x-self.x,e.y-self.y)<=self.radius:
                    e.hp-=self.damage
            self.tick=.5
        return self.life>0
    def draw(self):
        fade=max(0.0,min(1.0,self.life/4.0)); pulse=1.0+0.025*math.sin(self.life*7); r=int(self.radius*pulse)
        # Irregular impact scar: broken terrain plates, a collapsed off-center pit,
        # jagged shards and separated fissures (not a circular ring with spokes).
        surf=pygame.Surface((r*2+16,r*2+16),pygame.SRCALPHA); c=(r+8,r+8)
        rng=random.Random(int(self.x*17+self.y*31))
        def jagged(radius, count=17, wobble=.24, offset=0.0):
            pts=[]
            for i in range(count):
                a=math.tau*i/count+offset
                rr=radius*rng.uniform(1-wobble,1+wobble)
                pts.append((int(c[0]+math.cos(a)*rr),int(c[1]+math.sin(a)*rr*.82)))
            return pts
        outer=jagged(r*1.02,19,.22,.13)
        rim=jagged(r*.77,17,.30,.35)
        pit=jagged(r*.47,13,.33,.08)
        pygame.draw.polygon(surf,(8,3,17,int(205*fade)),outer)
        pygame.draw.polygon(surf,(38,12,62,int(190*fade)),rim)
        pygame.draw.polygon(surf,(112,35,176,int(115*fade)),rim,5)
        pygame.draw.polygon(surf,(13,5,24,int(235*fade)),pit)
        # Off-center violet molten fissure pool, with uneven broken edges.
        pool=jagged(r*.28,11,.42,.24)
        pygame.draw.polygon(surf,(85,25,150,int(150*fade)),pool)
        pygame.draw.polygon(surf,(190,105,255,int(160*fade)),pool,3)
        # Chunky terrain fragments around the pit; each shard points in a different direction.
        for i in range(11):
            a=math.tau*i/11+rng.uniform(-.16,.16)
            inner=rng.uniform(.43,.60)*r; outer=rng.uniform(.78,1.02)*r
            spread=rng.uniform(.10,.25)
            tip=(int(c[0]+math.cos(a)*outer),int(c[1]+math.sin(a)*outer*.82))
            p1=(int(c[0]+math.cos(a-spread)*inner),int(c[1]+math.sin(a-spread)*inner*.82))
            p2=(int(c[0]+math.cos(a+spread)*inner),int(c[1]+math.sin(a+spread)*inner*.82))
            pygame.draw.polygon(surf,(28,8,46,int(180*fade)),[p1,tip,p2])
            pygame.draw.lines(surf,(150,65,235,int(130*fade)),False,[p1,tip,p2],2)
        # Broken cracks branch outward, deliberately offset and discontinuous.
        for i in range(8):
            a=math.tau*i/8+rng.uniform(-.22,.22)
            start=rng.uniform(.34,.52)*r; end=rng.uniform(.82,1.10)*r
            bend=rng.uniform(-.16,.16)*r
            p0=(int(c[0]+math.cos(a)*start),int(c[1]+math.sin(a)*start*.82))
            pm=(int(c[0]+math.cos(a+.12)*((start+end)*.52)+bend),int(c[1]+math.sin(a+.12)*((start+end)*.52)*.82))
            p1=(int(c[0]+math.cos(a)*end),int(c[1]+math.sin(a)*end*.82))
            pygame.draw.lines(surf,(115,40,190,int(150*fade)),False,[p0,pm,p1],3)
            if i%2==0:
                branch=(int(pm[0]+math.cos(a-.5)*r*.18),int(pm[1]+math.sin(a-.5)*r*.15))
                pygame.draw.line(surf,(190,105,255,int(125*fade)),pm,branch,2)
        # A few bright, uneven fragments floating above the impact.
        for i in range(6):
            a=rng.random()*math.tau; rr=rng.uniform(.58,1.02)*r
            pos=(int(c[0]+math.cos(a)*rr),int(c[1]+math.sin(a)*rr*.82))
            size=rng.randint(3,7)
            pygame.draw.polygon(surf,(205,150,255,int(150*fade)),[(pos[0],pos[1]-size),(pos[0]+size,pos[1]+size//2),(pos[0]-size//2,pos[1]+size)])
        screen.blit(surf,(int(self.x-r-8),int(self.y-r-8)))

class EclipseAttackEffect:
    """Animated purple cosmic slash, portal vortex and black-hole eclipse."""
    def __init__(self, kind, x, y, direction=0, radius=230, duration=0.85):
        self.kind=kind; self.x=float(x); self.y=float(y); self.direction=direction
        self.radius=radius; self.duration=duration; self.life=duration
    def update(self, dt):
        self.life-=dt
        return self.life>0
    def draw(self):
        progress=max(0.0,min(1.0,1.0-self.life/self.duration)); fade=max(0.0,1.0-progress)
        x,y=int(self.x),int(self.y)
        if self.kind=='cleave':
            # Layered curved blade trail: violet outer glow, magenta body, pale edge.
            surf=pygame.Surface((WIDTH,HEIGHT),pygame.SRCALPHA)
            sweep=1.30; start=self.direction-0.78+progress*0.22
            points=[]
            for i in range(21):
                t=i/20; ang=start+sweep*t; r=(80+205*t)*(0.85+0.15*progress)
                bend=math.sin(t*math.pi)*22
                points.append((x+math.cos(ang)*r-math.sin(ang)*bend,
                              y+math.sin(ang)*r+math.cos(ang)*bend))
            thickness=max(3,int(30*(1-progress)+8))
            pygame.draw.lines(surf,(105,20,235,int(95*fade)),False,points,thickness+30)
            pygame.draw.lines(surf,(235,30,180,int(175*fade)),False,points,thickness+12)
            pygame.draw.lines(surf,(255,115,220,int(210*fade)),False,points,thickness)
            pygame.draw.lines(surf,(255,230,255,int(235*fade)),False,points,max(2,thickness//4))
            # Flying sparks along the slash.
            for i in range(12):
                t=(i/12+progress*0.8)%1.0; ang=start+sweep*t
                r=85+195*t
                px=x+math.cos(ang)*r; py=y+math.sin(ang)*r
                pygame.draw.circle(surf,(235,150,255,int(190*fade)),(int(px),int(py)),max(1,4-int(progress*3)))
            screen.blit(surf,(0,0))
        elif self.kind=='nova':
            # Expanding portal with rotating rings and a dark vortex center.
            r=max(8,int(self.radius*(0.22+0.78*progress)))
            surf=pygame.Surface((r*2+20,r*2+20),pygame.SRCALPHA); c=(r+10,r+10)
            surf.set_alpha(None)
            pygame.draw.circle(surf,(12,0,28,int(190*fade)),c,int(r*.74))
            pygame.draw.circle(surf,(5,0,12,int(220*fade)),c,int(r*.46))
            for ring,clr,thick in ((1.0,(150,35,255),9),(.88,(225,120,255),4),(.68,(90,20,210),6)):
                pygame.draw.circle(surf,(*clr,int(220*fade)),c,int(r*ring),max(1,int(thick*fade)))
            # Curving spiral arcs, made from short segments for a vortex effect.
            for arm in range(4):
                spiral=[]
                for i in range(45):
                    t=i/44; ang=arm*math.tau/4+progress*4.2+t*math.tau*1.45
                    rr=r*(0.18+0.82*t)
                    spiral.append((c[0]+math.cos(ang)*rr,c[1]+math.sin(ang)*rr))
                pygame.draw.lines(surf,(190,95,255,int(170*fade)),False,spiral,max(1,int(4*fade)))
            for i in range(28):
                ang=i*math.tau/28+progress*3.2
                p1=(c[0]+math.cos(ang)*r*.72,c[1]+math.sin(ang)*r*.72)
                p2=(c[0]+math.cos(ang)*r*1.08,c[1]+math.sin(ang)*r*1.08)
                pygame.draw.line(surf,(220,155,255,int(175*fade)),p1,p2,max(1,int(3*fade)))
            pygame.draw.circle(surf,(245,220,255,int(220*fade)),c,max(2,int(r*.10)))
            screen.blit(surf,(x-r-10,y-r-10))
        elif self.kind=='eclipse':
            # Screen-wide dim and a black hole surrounded by layered purple event horizon.
            overlay=pygame.Surface((WIDTH,HEIGHT),pygame.SRCALPHA); overlay.fill((8,0,20,int(85*fade)))
            screen.blit(overlay,(0,0)); r=max(12,int(34+self.radius*progress))
            halo=pygame.Surface((r*2+20,r*2+20),pygame.SRCALPHA); c=(r+10,r+10)
            pygame.draw.circle(halo,(95,15,205,int(65*fade)),c,int(r*1.18))
            pygame.draw.circle(halo,(160,45,255,int(220*fade)),c,r,max(2,int(12*fade)))
            pygame.draw.circle(halo,(245,180,255,int(220*fade)),c,max(1,int(r*.91)),max(1,int(4*fade)))
            pygame.draw.circle(halo,(40,5,95,int(200*fade)),c,max(1,int(r*.78)),max(1,int(5*fade)))
            pygame.draw.circle(halo,(2,0,8,int(255*fade)),c,int(r*.63))
            for i in range(48):
                ang=i*math.tau/48-progress*2.4
                inner=r*.72; outer=r*(1.12+(i%5)*.055)
                p1=(c[0]+math.cos(ang)*inner,c[1]+math.sin(ang)*inner)
                p2=(c[0]+math.cos(ang)*outer,c[1]+math.sin(ang)*outer)
                pygame.draw.line(halo,(185,90,255,int(175*fade)),p1,p2,max(1,int(2*fade)))
            screen.blit(halo,(x-r-10,y-r-10))

class Tower:
    def __init__(self,x,y,rarity,unit_name=None):
        self.x=x; self.y=y; self.rarity=rarity; self.data=DATA[rarity]; self.cool=0
        variants=UNIT_POOL.get(rarity,[('Standard',1,1,1)])
        already={t.unit_name for t in towers}
        chosen=next((v for v in variants if v[0]==unit_name),None)
        if rarity=='Deep Dark':
            # A pending fusion token always forces the next Deep Dark placement to be Eclipse Sovereign.
            if eclipse_fusion_tokens>0 and 'Eclipse Sovereign' not in already and unit_name is None:
                chosen=next((v for v in variants if v[0]=='Eclipse Sovereign'),None)
            elif ultra_unit_unlocked and 'Eclipse Sovereign' not in already and unit_name is None:
                chosen=next((v for v in variants if v[0]=='Eclipse Sovereign'),None)
            # Deep Dark variants are unique: one each, never duplicates.
            unique_names={'Dark Knight','Abyss Warden','Void Monarch','Eclipse Sovereign'}
            if chosen is not None and chosen[0] in unique_names and chosen[0] in already:
                chosen=None
            choices=[v for v in variants if v[0] not in unique_names or v[0] not in already]
            if chosen is None:
                if not choices: raise ValueError('All available Deep Dark units are already placed!')
                # DPD Luck affects only Dark Knight variant odds.
                weights=[(1.0+100.0*dpd_luck) if v[0]=='Dark Knight' else 20.0 for v in choices]
                chosen=random.choices(choices,weights=weights,k=1)[0]
        elif chosen is None:
            if rarity=='Infinity':
                limited={'Time Breaker'}
                choices=[v for v in variants if v[0] not in limited or v[0] not in already]
                chosen=random.choice(choices or variants)
            else:
                chosen=random.choice(variants)
        self.unit_name,self.damage_mult,self.range_mult,self.rate_mult=chosen
        self.damage=int(self.data['damage']*self.damage_mult)
        if self.unit_name in dd_ascensions:
            self.damage=int(self.damage*(1.5**min(dd_ascensions[self.unit_name],4)))
        self.range=int(self.data['range']*self.range_mult)
        self.rate=self.data['rate']*self.rate_mult
        self.visual_seed=sum(ord(c) for c in self.unit_name)
        self.passive=INFINITY_PASSIVES.get(self.unit_name) if rarity=='Infinity' else None
        self.anim_clock=0.0
        self.attack_flash=0.0
        self.dk_attack_count=0
        # Eclipse Sovereign's own ability state (not shared with Dark Knight).
        self.eclipse_ability_flash=0.0
    def update(self,dt):
        self.anim_clock+=dt; self.attack_flash=max(0.0,self.attack_flash-dt)
        self.eclipse_ability_flash=max(0.0,self.eclipse_ability_flash-dt)
        self.cool-=dt
        if self.cool>0: return
        active_boosters=booster_effects_for(self)
        effective_range=self.range*(1.15 if 'Range Beacon' in active_boosters else 1.0)
        targets=[e for e in enemies if math.hypot(e.x-self.x,e.y-self.y)<=effective_range]
        if not targets: return
        target=max(targets,key=lambda e:e.idx)
        shot_damage=self.damage+damage_bonus
        if 'Damage Beacon' in active_boosters: shot_damage=int(shot_damage*1.25)
        if self.unit_name=='God Slayer' and target.boss: shot_damage*=3
        if self.unit_name=='Infinity Core' and any(t is not self and t.rarity=='Infinity' and t.unit_name=='Infinity Core' and math.hypot(t.x-self.x,t.y-self.y)<=140 for t in towers): shot_damage*=1.25
        if self.unit_name=='Abyss Warden' and dd_ascensions.get(self.unit_name,0)>=5:
            for e in targets:
                if e is not target and math.hypot(e.x-target.x,e.y-target.y)<=180: e.hp-=int(shot_damage*0.8)
        if self.unit_name=='Void Monarch' and dd_ascensions.get(self.unit_name,0)>=5:
            shot_damage=int(shot_damage*1.75)
        if self.unit_name=='Eclipse Sovereign':
            # Signature attack: Eclipse Cleave, followed by two distinct ultra abilities.
            self.attack_flash=0.55
            self.eclipse_ability_flash=0.7
            self.dk_attack_count+=1
            eclipse_effects.append(EclipseAttackEffect('cleave',target.x,target.y,math.atan2(target.y-self.y,target.x-self.x)))
            base= self.damage+damage_bonus
            craters.append(Crater(target.x,target.y,base*2.0,185,4.5))
            particles.extend(Particle(target.x,target.y,random.choice([(95,20,180),(205,75,255),(240,210,255),(20,5,50)])) for _ in range(55))
            # ULTRA ABILITY 1 — Rift Nova every third strike: damage and brief freeze in a large radius.
            if self.dk_attack_count%3==0:
                radius=230
                for e in list(enemies):
                    if math.hypot(e.x-target.x,e.y-target.y)<=radius:
                        e.hp-=int(base*4.0)
                        e.frozen=max(e.frozen,0.65)
                craters.append(Crater(target.x,target.y,base*1.1,radius,2.8))
                eclipse_effects.append(EclipseAttackEffect('nova',target.x,target.y,radius=radius,duration=0.95))
                particles.extend(Particle(target.x,target.y,(170,65,255)) for _ in range(90))
                say('ECLIPSE SOVEREIGN: RIFT NOVA!',1.6)
            # ULTRA ABILITY 2 — Total Eclipse every seventh strike: global pulse + boss bonus.
            if self.dk_attack_count%7==0:
                eclipse_effects.append(EclipseAttackEffect('eclipse',target.x,target.y,radius=WIDTH*0.8,duration=1.35))
                for e in list(enemies):
                    e.hp-=int(base*6.0*(1.5 if e.boss else 1.0))
                    e.frozen=max(e.frozen,0.9)
                    particles.extend(Particle(e.x,e.y,(235,170,255)) for _ in range(5))
                particles.extend(Particle(target.x,target.y,(255,235,255)) for _ in range(120))
                say('ULTRA ABILITY: TOTAL ECLIPSE!',2.0)
            # Evolution 5 unlocks Sovereign Rupture: a larger, stronger nova every 10 attacks.
            if eclipse_upgrade_level>=5 and self.dk_attack_count%10==0:
                radius=360
                eclipse_effects.append(EclipseAttackEffect('eclipse',target.x,target.y,radius=radius,duration=2.0))
                for e in list(enemies):
                    if math.hypot(e.x-target.x,e.y-target.y)<=radius:
                        e.hp-=int(base*10.0*(2.0 if e.boss else 1.0))
                        e.frozen=max(e.frozen,1.1)
                craters.append(Crater(target.x,target.y,base*2.0,radius,3.8))
                particles.extend(Particle(target.x,target.y,random.choice([(80,5,150),(205,80,255),(240,220,255)])) for _ in range(150))
                say('SOVEREIGN ABSOLUTE: RUPTURE!',2.2)
            self.cool=2.35
            if any(e.final_boss and math.hypot(e.x-self.x,e.y-self.y)<=205 for e in enemies): self.cool+=1.5
            return
        if self.unit_name=='Dark Knight':
            # Dark Knight keeps its original soul-crater attack and ascension milestone.
            self.attack_flash=0.42
            self.dk_attack_count+=1
            craters.append(Crater(target.x,target.y,(self.damage+damage_bonus)*1.35,158,4.0))
            particles.extend(Particle(target.x,target.y,random.choice([(150,80,255),(210,175,255),(70,25,120),(245,225,255)])) for _ in range(42))
            if dk_upgrade_level>=5 and self.dk_attack_count%10==0:
                bonus_target=max(targets,key=lambda e:e.hp) if targets else target
                bonus_target.hp-=int((self.damage+damage_bonus)*2.5)
                craters.append(Crater(bonus_target.x,bonus_target.y,(self.damage+damage_bonus)*2.5,210,5.0))
                particles.extend(Particle(bonus_target.x,bonus_target.y,(225,170,255)) for _ in range(70))
                say('DARK KNIGHT: EXTRA SOUL STRIKE!',1.2)
            self.cool=4.0
            if any(e.final_boss and math.hypot(e.x-self.x,e.y-self.y)<=205 for e in enemies): self.cool+=3.0
            return
        splash=self.unit_name in AOE_UNITS or self.rarity in ('Mythic','Ancient','Divine','Celestial','Void','Omega','Infinity','Deep Dark')
        splash_radius=125 if self.unit_name=='Omniverse Cannon' else 78 if self.unit_name in AOE_UNITS else 58 if splash else 0
        splash_ratio=0.7 if self.unit_name=='Omniverse Cannon' else 0.45
        freeze_duration=1.0 if self.unit_name=='Absolute Zero' else 0.5 if self.unit_name=='Time Breaker' else 0.0
        bullets.append(Bullet(self.x,self.y,target,shot_damage,self.data['color'],splash,self.unit_name,splash_radius,splash_ratio,freeze_duration))
        effective_rate=self.rate*(1.2 if 'Speed Beacon' in active_boosters else 1.0)
        self.cool=1/effective_rate
        if any(e.final_boss and math.hypot(e.x-self.x,e.y-self.y)<=205 for e in enemies): self.cool+=3.0
    def draw(self):
        col = self.data['color']
        x, y = int(self.x), int(self.y)
        name = self.unit_name.lower()
        if name == 'dark knight':
            col = (185, 35, 255)  # neon purple
        # Eclipse Sovereign floats and gently sways instead of standing rigidly.
        if name == 'eclipse sovereign':
            x += int(math.sin(self.anim_clock * 1.7) * 3.0)
            y += int(math.sin(self.anim_clock * 2.3) * 4.0)

        # Animated rarity glow, pulsing outline, and idle energy ring.
        pulse=1.0+0.08*math.sin(self.anim_clock*3.0)
        glow_radius=int((25 if self.rarity in ('Mythic','Ancient','Divine','Celestial','Void','Omega','Infinity','Deep Dark') else 21)*pulse)
        pygame.draw.circle(screen,col,(x,y),glow_radius,1)
        if self.rarity in ('Epic','Ultra','Legendary','Mythic','Ancient','Divine','Celestial','Void','Omega','Infinity','Deep Dark'):
            pygame.draw.circle(screen,col,(x,y),glow_radius+4,2)
        # Detailed tower base, shadows and distinct silhouettes (not simple circles).
        pygame.draw.ellipse(screen, (7, 10, 17), (x-25, y+13, 50, 16))
        pygame.draw.circle(screen, (18, 24, 35), (x, y+2), 23)
        pygame.draw.circle(screen, (55, 65, 82), (x, y+2), 21, 2)
        pygame.draw.circle(screen, col, (x, y+2), 18, 2)
        pygame.draw.arc(screen, (105,115,135), (x-19,y-17,38,38),0,math.pi,2)
        pygame.draw.circle(screen, (28, 34, 45), (x, y), 21)
        pygame.draw.circle(screen, col, (x, y), 22, 2)
        if name=='eclipse sovereign':
            # Eclipse Sovereign: obsidian armor, crown, cyan chest-core, violet eclipse,
            # and long floating shadow ribbons based on the user's visual reference.
            pulse=1.0+0.10*math.sin(self.anim_clock*4.0)
            halo=int(42*pulse)
            # Cosmic eclipse halo and outer purple portal.
            pygame.draw.circle(screen,(8,1,18),(x,y),halo)
            pygame.draw.circle(screen,(92,20,170),(x,y),halo,3)
            pygame.draw.circle(screen,(205,90,255),(x,y),int(34*pulse),2)
            pygame.draw.arc(screen,(245,205,255),(x-48,y-48,96,96),self.anim_clock*1.1,self.anim_clock*1.1+math.pi*1.35,3)
            pygame.draw.arc(screen,(125,35,235),(x-53,y-53,106,106),-self.anim_clock*0.8,-self.anim_clock*0.8+math.pi*1.2,2)
            # Sweeping shadow ribbons / cape silhouette behind the body.
            pygame.draw.polygon(screen,(7,2,18),[(x-9,y-7),(x-27,y-16),(x-42,y-24),(x-32,y-7),(x-46,y+8),(x-23,y+13),(x-13,y+19)])
            pygame.draw.polygon(screen,(7,2,18),[(x+9,y-7),(x+27,y-16),(x+42,y-24),(x+32,y-7),(x+46,y+8),(x+23,y+13),(x+13,y+19)])
            pygame.draw.polygon(screen,(22,4,42),[(x-13,y+4),(x-32,y+18),(x-47,y+29),(x-35,y+26),(x-24,y+38),(x-8,y+23)])
            pygame.draw.polygon(screen,(22,4,42),[(x+13,y+4),(x+32,y+18),(x+47,y+29),(x+35,y+26),(x+24,y+38),(x+8,y+23)])
            # Shoulder plates and armored torso.
            pygame.draw.polygon(screen,(5,3,14),[(x-9,y-18),(x-20,y-24),(x-34,y-17),(x-27,y-7),(x-16,y-9)])
            pygame.draw.polygon(screen,(5,3,14),[(x+9,y-18),(x+20,y-24),(x+34,y-17),(x+27,y-7),(x+16,y-9)])
            pygame.draw.polygon(screen,(75,22,135),[(x-19,y-18),(x-10,y-25),(x+10,y-25),(x+19,y-18),(x+14,y+17),(x,y+25),(x-14,y+17)])
            pygame.draw.polygon(screen,(8,3,20),[(x-13,y-17),(x-7,y-22),(x+7,y-22),(x+13,y-17),(x+10,y+12),(x,y+21),(x-10,y+12)])
            pygame.draw.polygon(screen,(160,65,255),[(x-18,y-17),(x-10,y-23),(x,y-20),(x+10,y-23),(x+18,y-17),(x+12,y+14),(x,y+23),(x-12,y+14)],2)
            # Crowned helm with bright cyan face slit.
            pygame.draw.polygon(screen,(5,2,16),[(x-11,y-24),(x-16,y-37),(x-8,y-32),(x,y-43),(x+8,y-32),(x+16,y-37),(x+11,y-24),(x+7,y-13),(x-7,y-13)])
            pygame.draw.polygon(screen,(110,35,210),[(x-11,y-24),(x-16,y-37),(x-8,y-32),(x,y-43),(x+8,y-32),(x+16,y-37),(x+11,y-24)],2)
            pygame.draw.line(screen,(70,220,255),(x-7,y-26),(x+7,y-26),3)
            pygame.draw.line(screen,(185,245,255),(x-4,y-26),(x+4,y-26),1)
            # Chest orb, concentric cyan glow.
            pygame.draw.circle(screen,(15,75,120),(x,y-5),11)
            pygame.draw.circle(screen,(80,220,255),(x,y-5),8,2)
            pygame.draw.circle(screen,(230,255,255),(x,y-5),4)
            pygame.draw.circle(screen,(190,255,255),(x,y-5),2)
            # Progressive body evolution: legs at level 2, arms at level 3, wings at level 4.
            evo=max(0,min(5,int(globals().get('eclipse_upgrade_level',0))))
            if evo>=2:
                gait=math.sin(self.anim_clock*9.0)*3
                pygame.draw.polygon(screen,(8,3,20),[(x-8,y+18),(x-14,y+28),(x-12+gait,y+40),(x-3,y+40),(x-2,y+25)])
                pygame.draw.polygon(screen,(8,3,20),[(x+8,y+18),(x+14,y+28),(x+12-gait,y+40),(x+3,y+40),(x+2,y+25)])
                pygame.draw.lines(screen,(130,45,225),False,[(x-14,y+28),(x-12+gait,y+40),(x-3,y+40)],2)
                pygame.draw.lines(screen,(130,45,225),False,[(x+14,y+28),(x+12-gait,y+40),(x+3,y+40)],2)
            if evo>=3:
                arm_sway=math.sin(self.anim_clock*4.0)*4
                pygame.draw.polygon(screen,(7,2,18),[(x-18,y-16),(x-30,y-10),(x-34,y+7+arm_sway),(x-27,y+12+arm_sway),(x-20,y+3)])
                pygame.draw.polygon(screen,(7,2,18),[(x+18,y-16),(x+30,y-10),(x+34,y+7-arm_sway),(x+27,y+12-arm_sway),(x+20,y+3)])
                pygame.draw.circle(screen,(155,50,255),(x-32,y+9+int(arm_sway)),5)
                pygame.draw.circle(screen,(155,50,255),(x+32,y+9-int(arm_sway)),5)
            if evo>=4:
                wing_wave=math.sin(self.anim_clock*3.2)*6
                pygame.draw.polygon(screen,(12,3,28),[(x-12,y-12),(x-35,y-28),(x-48,y-16+wing_wave),(x-42,y+1),(x-30,y-5),(x-16,y+10)])
                pygame.draw.polygon(screen,(12,3,28),[(x+12,y-12),(x+35,y-28),(x+48,y-16-wing_wave),(x+42,y+1),(x+30,y-5),(x+16,y+10)])
                pygame.draw.lines(screen,(165,65,255),False,[(x-12,y-12),(x-35,y-28),(x-48,y-16+wing_wave),(x-42,y+1)],2)
                pygame.draw.lines(screen,(165,65,255),False,[(x+12,y-12),(x+35,y-28),(x+48,y-16-wing_wave),(x+42,y+1)],2)
            if evo>=5 and int(self.anim_clock*2)%2==0:
                pygame.draw.circle(screen,(235,120,255),(x,y),int(58+4*math.sin(self.anim_clock*5)),2)
            # Four orbiting obsidian shards with violet edges.
            for shard in range(4):
                ang=self.anim_clock*1.5+shard*math.tau/4
                sx=x+math.cos(ang)*39; sy=y+math.sin(ang)*30
                pts=[(int(sx),int(sy-6)),(int(sx+5),int(sy)),(int(sx),int(sy+6)),(int(sx-5),int(sy))]
                pygame.draw.polygon(screen,(9,2,22),pts)
                pygame.draw.polygon(screen,(200,105,255),pts,1)
            if self.attack_flash>0:
                pygame.draw.circle(screen,(255,235,255),(x,y),int(48+14*math.sin(self.anim_clock*20)),3)
            if self.eclipse_ability_flash>0:
                pygame.draw.circle(screen,(175,45,255),(x,y),int(60+12*math.sin(self.anim_clock*18)),3)
                pygame.draw.circle(screen,(245,220,255),(x,y),int(50+8*math.sin(self.anim_clock*18)),1)
        elif any(k in name for k in ('sniper', 'piercer', 'railgun')):
            pygame.draw.rect(screen, (48, 54, 65), (x-13, y-10, 26, 22), border_radius=5)
            pygame.draw.rect(screen, (85, 95, 110), (x-4, y-4, 25, 8), border_radius=3)
            pygame.draw.rect(screen, col, (x+16, y-2, 12, 4), border_radius=2)
            pygame.draw.circle(screen, (20, 24, 32), (x, y), 5)
        elif any(k in name for k in ('frost', 'ice')):
            pygame.draw.polygon(screen, (45, 68, 92), [(x,y-18),(x+15,y),(x,y+18),(x-15,y)])
            pygame.draw.polygon(screen, col, [(x,y-13),(x+10,y),(x,y+13),(x-10,y)])
            pygame.draw.line(screen, WHITE, (x-10,y), (x+10,y), 2)
        elif any(k in name for k in ('double', 'twin', 'rapid')):
            pygame.draw.rect(screen, (50, 58, 70), (x-14,y-12,28,24), border_radius=5)
            for off in (-6, 6):
                pygame.draw.rect(screen, col, (x+3,y+off-2,16,4), border_radius=2)
                pygame.draw.circle(screen, WHITE, (x-7,y+off),2)
        elif any(k in name for k in ('rocket','bomb','cannon','ender','bombardier')):
            pygame.draw.rect(screen, (45,52,64), (x-13,y-13,26,26), border_radius=5)
            pygame.draw.rect(screen, col, (x-5,y-9,10,18), border_radius=3)
            pygame.draw.rect(screen, (23,27,34), (x-3,y-18,6,12), border_radius=2)
        elif any(k in name for k in ('tesla','storm','arc','light','caster')):
            pygame.draw.rect(screen, (42,50,64), (x-12,y-14,24,28), border_radius=4)
            pygame.draw.polygon(screen, col, [(x-4,y-13),(x+5,y-3),(x-2,y+2),(x+6,y+13),(x-7,y+3),(x-1,y-2)])
            pygame.draw.line(screen, WHITE, (x-2,y-8),(x+2,y+8),2)
        elif 'dark knight' in name:
            # Premium Dark Knight silhouette: animated violet aura, layered armor, cape and ornate soul blade.
            aura=1.0+0.10*math.sin(self.anim_clock*4.0)
            pygame.draw.circle(screen,(12,3,22),(x,y),int(31*aura),2)
            pygame.draw.circle(screen,(185,35,255),(x,y),int(27*aura),3)
            pygame.draw.ellipse(screen,(3,2,8),(x-25,y+13,50,16))
            # Flowing shadow cape, split tails
            pygame.draw.polygon(screen,(5,3,12),[(x-13,y-16),(x-23,y-8),(x-25,y+18),(x-16,y+12),(x-7,y+24),(x-5,y+12)])
            pygame.draw.polygon(screen,(5,3,12),[(x+13,y-16),(x+23,y-8),(x+25,y+18),(x+16,y+12),(x+7,y+24),(x+5,y+12)])
            pygame.draw.line(screen,(170,25,245),(x-19,y-4),(x-17,y+16),2)
            pygame.draw.line(screen,(170,25,245),(x+19,y-4),(x+17,y+16),2)
            # Shoulder plates and torso armor
            pygame.draw.polygon(screen,(8,5,18),[(x-18,y-14),(x-27,y-20),(x-22,y-9),(x-15,y-3),(x-11,y-12)])
            pygame.draw.polygon(screen,(8,5,18),[(x+18,y-14),(x+27,y-20),(x+22,y-9),(x+15,y-3),(x+11,y-12)])
            pygame.draw.polygon(screen,(20,8,38),[(x-12,y-17),(x-7,y-24),(x+7,y-24),(x+12,y-17),(x+10,y+12),(x-10,y+12)])
            pygame.draw.polygon(screen,(4,3,10),[(x-8,y-19),(x,y-25),(x+8,y-19),(x+6,y+9),(x-6,y+9)])
            pygame.draw.line(screen,(210,55,255),(x,y-20),(x,y+8),2)
            pygame.draw.polygon(screen,(155,20,235),[(x-10,y+5),(x,y+12),(x+10,y+5),(x+7,y+14),(x-7,y+14)])
            # Crowned helmet with horned crest and glowing visor
            pygame.draw.polygon(screen,(5,3,12),[(x-11,y-20),(x-9,y-31),(x,y-37),(x+9,y-31),(x+11,y-20),(x+7,y-13),(x-7,y-13)])
            pygame.draw.polygon(screen,(185,35,255),[(x-9,y-28),(x-16,y-38),(x-12,y-23),(x-5,y-27)])
            pygame.draw.polygon(screen,(185,35,255),[(x+9,y-28),(x+16,y-38),(x+12,y-23),(x+5,y-27)])
            pygame.draw.line(screen,(235,175,255),(x-7,y-18),(x+7,y-18),3)
            pygame.draw.line(screen,(210,65,255),(x-6,y-18),(x+6,y-18),1)
            pygame.draw.circle(screen,(245,220,255),(x-5,y-18),2)
            pygame.draw.circle(screen,(245,220,255),(x+5,y-18),2)
            # Natural sword animation: short wind-up, fast sweep, then controlled recovery.
            idle_angle=-0.82+0.035*math.sin(self.anim_clock*1.7)
            blade_angle=idle_angle
            swing_progress=0.0
            if self.attack_flash>0:
                swing_progress=max(0.0,min(1.0,1.0-self.attack_flash/0.42))
                if swing_progress<0.22:
                    # Pull the blade back before the strike.
                    t=swing_progress/0.22
                    t=t*t*(3.0-2.0*t)
                    blade_angle=idle_angle-(0.62*t)
                elif swing_progress<0.68:
                    # Fast, smooth cutting arc.
                    t=(swing_progress-0.22)/0.46
                    t=1.0-(1.0-t)**3
                    blade_angle=(idle_angle-0.62)+(1.78*t)
                else:
                    # Follow-through and return to the ready pose.
                    t=(swing_progress-0.68)/0.32
                    t=t*t*(3.0-2.0*t)
                    blade_angle=(idle_angle+1.16)*(1.0-t)+idle_angle*t
            hx,hy=x+13,y+1
            blade_len=48
            bx=x+math.cos(blade_angle)*blade_len
            by=y+math.sin(blade_angle)*blade_len
            # Grip, crossguard, pommel, blade core and edge.
            gx,gy=x+18,y+10
            pygame.draw.line(screen,(8,3,18),(hx,hy),(gx,gy),8)
            pygame.draw.line(screen,(220,175,255),(hx-5,hy+4),(hx+6,hy-6),4)
            pygame.draw.circle(screen,(235,200,255),(gx,gy),4)
            pygame.draw.line(screen,(15,3,35),(gx,gy),(bx,by),12)
            pygame.draw.line(screen,(190,45,255),(gx,gy),(bx,by),7)
            pygame.draw.line(screen,(250,235,255),(gx,gy),(bx,by),2)
            tip=(int(bx),int(by))
            pygame.draw.polygon(screen,(225,185,255),[(int(bx),int(by)),(int(bx-math.cos(blade_angle+math.pi/2)*4),int(by-math.sin(blade_angle+math.pi/2)*4)),(int(bx-math.cos(blade_angle)*7),int(by-math.sin(blade_angle)*7))])
            pygame.draw.circle(screen,(235,195,255),tip,3)
            if self.attack_flash>0 and 0.16<=swing_progress<=0.82:
                # Multi-layer neon-purple/black slicing trail, with a sharp white-violet edge.
                fade=max(0.0,min(1.0,(swing_progress-0.16)/0.66))
                slash_col=(int(215-55*fade),int(35-15*fade),255)
                start_ang=blade_angle-0.95
                end_ang=blade_angle+0.42
                pygame.draw.arc(screen,(20,5,35),(x-61,y-61,122,122),start_ang,end_ang,10)
                pygame.draw.arc(screen,(95,10,175),(x-56,y-56,112,112),start_ang+0.03,end_ang,7)
                pygame.draw.arc(screen,slash_col,(x-50,y-50,100,100),start_ang+0.08,end_ang-0.03,4)
                pygame.draw.arc(screen,(245,225,255),(x-45,y-45,90,90),start_ang+0.13,end_ang-0.08,2)
                # Short energy streaks radiate along the swing to sell the cut.
                for trail in range(3):
                    ang=blade_angle-0.55+trail*0.23
                    inner=(x+math.cos(ang)*24,y+math.sin(ang)*24)
                    outer=(x+math.cos(ang)*58,y+math.sin(ang)*58)
                    pygame.draw.line(screen,(30,5,48),inner,outer,6)
                    pygame.draw.line(screen,(slash_col),inner,outer,2)
            # Ascension stages visibly alter Dark Knight's armor after each upgrade.
            ascension_colors=[(185,35,255),(205,65,255),(225,100,255),(245,135,255),(255,190,255)]
            if dk_upgrade_level>0:
                tier_col=ascension_colors[min(dk_upgrade_level-1,4)]
                pygame.draw.circle(screen,(8,3,18),(x,y),29,3)
                pygame.draw.polygon(screen,(7,5,15),[(x-22,y-9),(x-31,y-18),(x-25,y+3),(x-14,y+9)])
                pygame.draw.polygon(screen,(7,5,15),[(x+22,y-9),(x+31,y-18),(x+25,y+3),(x+14,y+9)])
                pygame.draw.line(screen,tier_col,(x-17,y-12),(x-23,y-23),3)
                pygame.draw.line(screen,tier_col,(x+17,y-12),(x+23,y-23),3)
                pygame.draw.polygon(screen,tier_col,[(x-8,y-25),(x-4,y-33),(x,y-27),(x+4,y-33),(x+8,y-25)],2)
                pygame.draw.circle(screen,(245,225,255),(x,y+2),4+dk_upgrade_level,1)
                if dk_upgrade_level>=3:
                    pygame.draw.arc(screen,tier_col,(x-34,y-34,68,68),self.anim_clock*1.8,self.anim_clock*1.8+math.pi*1.3,3)
                if dk_upgrade_level>=5:
                    pygame.draw.polygon(screen,(8,2,18),[(x-26,y-20),(x-35,y-31),(x-28,y-9)])
                    pygame.draw.polygon(screen,(8,2,18),[(x+26,y-20),(x+35,y-31),(x+28,y-9)])
                    pygame.draw.circle(screen,(255,215,255),(x,y-30),4)
        elif any(k in name for k in ('black hole','void','galaxy','infinity','dark matter')):
            pygame.draw.circle(screen, (18,8,32), (x,y), 13)
            pygame.draw.circle(screen, col, (x,y), 14, 3)
            pygame.draw.ellipse(screen, col, (x-21,y-7,42,14),2)
            pygame.draw.circle(screen, WHITE, (x,y), 4)
        elif any(k in name for k in ('dragon','flame','inferno','fire')):
            pygame.draw.polygon(screen, (100,38,25), [(x-13,y+10),(x-8,y-9),(x,y-18),(x+13,y+10)])
            pygame.draw.polygon(screen, (255,225,95), [(x,y-13),(x+8,y+7),(x,y+3),(x-7,y+8)])
        else:
            pygame.draw.rect(screen, (42,50,62), (x-12,y-12,24,24), border_radius=5)
            pygame.draw.rect(screen, col, (x-7,y-7,14,14), border_radius=3)
            pygame.draw.rect(screen, (22,27,34), (x-3,y-18,6,12), border_radius=2)
        # Small per-unit glyph makes otherwise similar silhouettes visually distinct.
        glyph=self.visual_seed%4
        if glyph==0:
            pygame.draw.circle(screen,WHITE,(x,y),4,1)
        elif glyph==1:
            pygame.draw.polygon(screen,WHITE,[(x,y-5),(x+5,y),(x,y+5),(x-5,y)],1)
        elif glyph==2:
            pygame.draw.line(screen,WHITE,(x-5,y-4),(x+5,y+4),2); pygame.draw.line(screen,WHITE,(x+5,y-4),(x-5,y+4),2)
        else:
            pygame.draw.rect(screen,WHITE,(x-3,y-3,6,6),1)
        # Name-seeded unique ornament: different spike count and inner emblem per unit.
        spike_count=3+(self.visual_seed%6)
        for i in range(spike_count):
            angle=math.tau*i/spike_count+(self.visual_seed%17)*0.07
            inner=14; outer=19+(self.visual_seed%4)
            a=(x+math.cos(angle)*inner,y+math.sin(angle)*inner)
            b=(x+math.cos(angle)*outer,y+math.sin(angle)*outer)
            pygame.draw.line(screen,col,a,b,2)
        emblem=self.visual_seed%7
        if emblem in (0,3): pygame.draw.circle(screen,WHITE,(x,y),3,1)
        elif emblem in (1,4): pygame.draw.polygon(screen,WHITE,[(x,y-4),(x+4,y),(x,y+4),(x-4,y)],1)
        elif emblem in (2,5): pygame.draw.line(screen,WHITE,(x-4,y),(x+4,y),2); pygame.draw.line(screen,WHITE,(x,y-4),(x,y+4),2)
        else: pygame.draw.rect(screen,WHITE,(x-3,y-3,6,6),1)
        if self.rarity in ('Legendary','Mythic','Ancient','Divine','Celestial','Void','Omega','Infinity','Deep Dark'):
            for i in range(3):
                ang=self.anim_clock*1.6+i*math.tau/3
                px=x+math.cos(ang)*27; py=y+math.sin(ang)*20
                pygame.draw.circle(screen,col,(int(px),int(py)),2)
                pygame.draw.circle(screen,WHITE,(int(px),int(py)),1)
        label = SMALL.render(self.unit_name, True, WHITE)
        screen.blit(label, label.get_rect(center=(x, y-32)))
        if self.unit_name=='Eclipse Sovereign':
            ability_label=SMALL.render('RIFT NOVA / TOTAL ECLIPSE',True,(220,155,255))
            screen.blit(ability_label,ability_label.get_rect(center=(x,y+36)))
        if self.passive:
            p_label=SMALL.render('INFINITY PASSIVE',True,(220,180,255))
            screen.blit(p_label,p_label.get_rect(center=(x,y+34)))

class Bullet:
    def __init__(self,x,y,target,damage,color,splash=False,kind='basic',splash_radius=58,splash_ratio=0.45,freeze_duration=0.0):
        self.x=x; self.y=y; self.target=target; self.damage=damage; self.color=color
        self.speed=460; self.splash=splash; self.kind=kind.lower(); self.visual_seed=sum(ord(c) for c in self.kind); self.age=0.0; self.splash_radius=splash_radius; self.splash_ratio=splash_ratio; self.freeze_duration=freeze_duration
    def update(self,dt):
        self.age+=dt
        if self.target not in enemies: return False
        dx=self.target.x-self.x; dy=self.target.y-self.y; d=math.hypot(dx,dy)
        if d<8:
            hit_damage=self.damage*3 if 'god slayer' in self.kind and self.target.boss else self.damage
            self.target.hp-=hit_damage
            if self.freeze_duration>0:
                self.target.frozen=max(self.target.frozen,self.freeze_duration)
                particles.extend(Particle(self.target.x,self.target.y,(120,220,255)) for _ in range(8))
            particles.extend(Particle(self.target.x,self.target.y,self.color) for _ in range(4))
            if self.splash:
                for e in enemies:
                    if e is not self.target and math.hypot(e.x-self.target.x,e.y-self.target.y)<self.splash_radius: e.hp-=self.damage*self.splash_ratio
            return False
        if d: self.x+=dx/d*self.speed*dt; self.y+=dy/d*self.speed*dt
        return True
    def draw(self):
        p=(int(self.x),int(self.y)); n=self.kind; seed=self.visual_seed
        # Each unit gets a name-seeded projectile signature: distinct shape, trail, and accent.
        accent=(min(255,self.color[0]+70),min(255,self.color[1]+70),min(255,self.color[2]+70))
        trail_len=7+(seed%9)
        angle=math.atan2(self.target.y-self.y,self.target.x-self.x) if self.target in enemies else (seed%360)*math.pi/180
        tail=(int(p[0]-math.cos(angle)*trail_len),int(p[1]-math.sin(angle)*trail_len))
        pygame.draw.line(screen,self.color,tail,p,2+(seed%3))
        style=seed%12
        if style==0 or any(k in n for k in ('sniper','railgun','piercer')):
            pygame.draw.line(screen,accent,(p[0]-8,p[1]-2),(p[0]+8,p[1]+2),4); pygame.draw.circle(screen,WHITE,p,2)
        elif style==1 or any(k in n for k in ('rocket','bomb','cannon','ender')):
            pygame.draw.circle(screen,self.color,p,6); pygame.draw.circle(screen,GOLD,p,3); pygame.draw.circle(screen,WHITE,p,1)
        elif style==2 or any(k in n for k in ('tesla','storm','arc','light')):
            pts=[(p[0]-6,p[1]+4),(p[0]-1,p[1]-3),(p[0]+2,p[1]+1),(p[0]+6,p[1]-5)]
            pygame.draw.lines(screen,WHITE,False,pts,3); pygame.draw.circle(screen,self.color,p,3)
        elif style==3 or any(k in n for k in ('frost','ice','absolute zero')):
            pygame.draw.polygon(screen,self.color,[(p[0],p[1]-7),(p[0]+6,p[1]),(p[0],p[1]+7),(p[0]-6,p[1])]); pygame.draw.circle(screen,WHITE,p,2)
        elif style==4 or any(k in n for k in ('poison','shadow','void','black hole','galaxy')):
            pygame.draw.circle(screen,self.color,p,6); pygame.draw.circle(screen,(20,15,30),p,3); pygame.draw.circle(screen,accent,p,7,1)
        elif style==5 or any(k in n for k in ('flame','inferno','dragon')):
            pygame.draw.circle(screen,(255,220,100),p,7); pygame.draw.circle(screen,self.color,p,5); pygame.draw.circle(screen,WHITE,p,2)
        elif style==6:
            pygame.draw.polygon(screen,self.color,[(p[0],p[1]-7),(p[0]+4,p[1]-2),(p[0]+7,p[1]),(p[0]+2,p[1]+3),(p[0],p[1]+7),(p[0]-4,p[1]+2),(p[0]-7,p[1]),(p[0]-3,p[1]-3)])
            pygame.draw.circle(screen,WHITE,p,2)
        elif style==7:
            pygame.draw.circle(screen,self.color,p,5,2); pygame.draw.circle(screen,accent,p,2); pygame.draw.circle(screen,WHITE,p,1)
        elif style==8:
            pygame.draw.rect(screen,self.color,(p[0]-5,p[1]-5,10,10),border_radius=2); pygame.draw.line(screen,WHITE,(p[0]-4,p[1]+4),(p[0]+4,p[1]-4),2)
        elif style==9:
            pygame.draw.polygon(screen,self.color,[(p[0]-6,p[1]-3),(p[0]+5,p[1]-5),(p[0]+6,p[1]+3),(p[0]-3,p[1]+6)]); pygame.draw.circle(screen,WHITE,p,2)
        elif style==10:
            pygame.draw.circle(screen,self.color,p,6,2); pygame.draw.line(screen,WHITE,(p[0]-5,p[1]),(p[0]+5,p[1]),2); pygame.draw.line(screen,accent,(p[0],p[1]-5),(p[0],p[1]+5),2)
        else:
            pygame.draw.polygon(screen,self.color,[(p[0],p[1]-6),(p[0]+5,p[1]+4),(p[0]-5,p[1]+4)]); pygame.draw.circle(screen,WHITE,p,2)
        # A subtle rotating sparkle unique to the projectile's name.
        if seed%3==0:
            phase=self.age*8+(seed%13)
            q=(int(p[0]+math.cos(phase)*7),int(p[1]+math.sin(phase)*7))
            pygame.draw.circle(screen,accent,q,1+(seed%2))

class Particle:
    def __init__(self,x,y,color):
        self.x=x; self.y=y; self.color=color; a=random.random()*math.tau; speed=random.uniform(35,130
        ); self.vx=math.cos(a)*speed; self.vy=math.sin(a)*speed; self.life=.35
    def update(self,dt): self.x+=self.vx*dt; self.y+=self.vy*dt; self.life-=dt; return self.life>0
    def draw(self): pygame.draw.circle(screen,self.color,(int(self.x),int(self.y)),max(1,int(4*self.life/.35)))

for saved in pending_towers:
    if isinstance(saved,dict) and saved.get('rarity') in DATA:
        try:
            sx=float(saved.get('x',100)); sy=float(saved.get('y',100))
            if can_place(sx,sy) and len(towers)<MAX_TOWERS: towers.append(Tower(sx,sy,saved['rarity'],saved.get('unit')))
        except (ValueError,TypeError): pass


def start_wave():
    global wave,wave_active,to_spawn,spawn_timer,boss_wave
    if wave_active or enemies: say('Finish the current wave first!'); return
    wave+=1; boss_wave=(wave%5==0); to_spawn=1 if boss_wave else max(1,int((5+wave*2)*difficulty_scale()+0.5))
    spawn_timer=0; wave_active=True; say('ULTRA FINAL BOSS — WAVE 100!' if selected_map=='Ultra Hard' and wave==100 else ('FINAL BOSS WAVE 50!' if wave==50 and selected_map!='Ultra Hard' else (f'BOSS WAVE {wave}!' if boss_wave else f'Wave {wave} started!')))

def skip_wave_spawn_all():
    global to_spawn,spawn_timer
    # Skip is only available after Start Wave; it instantly spawns the remaining enemies.
    if not wave_active:
        say('Press START WAVE before using SKIP!'); return
    count=to_spawn
    for _ in range(count):
        enemies.append(Enemy(boss=boss_wave and wave%5==0 and count==1))
    to_spawn=0; spawn_timer=0
    say(f'SKIPPED SPAWNING for wave {wave}! {count} remaining enemies spawned instantly!')

def draw_background():
    theme=MAPS[selected_map]
    screen.fill(BG); pygame.draw.rect(screen,theme['ground'],(0,85,MAP_W,HEIGHT-85))
    decor=random.Random(44)
    # Map-specific ambience, with a fixed seed so decorations do not flicker.
    if selected_map=='Frozen Kingdom':
        for _ in range(230):
            px,py=decor.randint(8,MAP_W-8),decor.randint(96,HEIGHT-8)
            pygame.draw.circle(screen,(220,240,255),(px,py),decor.choice([1,1,2]))
        for _ in range(28):
            px,py=decor.randint(20,MAP_W-20),decor.randint(105,HEIGHT-20)
            if not on_path(px,py):
                pygame.draw.polygon(screen,(35,95,125),[(px,py-17),(px-8,py+8),(px+8,py+8)])
                pygame.draw.polygon(screen,(70,145,180),[(px,py-12),(px-6,py+6),(px+6,py+6)])
    elif selected_map=='Volcanic Lands':
        for _ in range(95):
            px,py=decor.randint(8,MAP_W-8),decor.randint(96,HEIGHT-8)
            pygame.draw.circle(screen,(150,60,35),(px,py),decor.choice([1,2,3]))
    else:
        for _ in range(190):
            px,py=decor.randint(8,MAP_W-8),decor.randint(96,HEIGHT-8)
            c=decor.choice([(34,70,49),(38,78,53),(29,63,45),(49,87,57)]) if selected_map=='Green Valley' else (65,45,90)
            pygame.draw.circle(screen,c,(px,py),decor.choice([1,1,2,3]))
        for _ in range(35):
            px,py=decor.randint(15,MAP_W-15),decor.randint(105,HEIGHT-15)
            if not on_path(px,py):
                pygame.draw.ellipse(screen,(18,43,32),(px-7,py-4,15,9))
                pygame.draw.circle(screen,(52,100,61),(px-3,py-2),4); pygame.draw.circle(screen,(60,108,70),(px+3,py-2),4)
    dark,light=theme['road']
    pygame.draw.lines(screen,(12,25,21),False,PATH,64)
    pygame.draw.lines(screen,dark,False,PATH,58)
    pygame.draw.lines(screen,light,False,PATH,48)
    pygame.draw.lines(screen,light,False,PATH,42)
    pygame.draw.lines(screen,WHITE if selected_map=='Frozen Kingdom' else (175,145,110),False,PATH,3)
    for i in range(1,len(PATH)-1): pygame.draw.circle(screen,dark,PATH[i],26,2)
    start_col=(80,220,135) if selected_map=='Green Valley' else (120,230,255) if selected_map=='Frozen Kingdom' else (255,130,70) if selected_map=='Volcanic Lands' else (200,120,255)
    end_col=(240,110,80) if selected_map!='Frozen Kingdom' else (80,120,255)
    pygame.draw.circle(screen,start_col,PATH[0],19); pygame.draw.circle(screen,(20,75,42),PATH[0],12)
    pygame.draw.circle(screen,end_col,PATH[-1],23); pygame.draw.circle(screen,(80,25,30),PATH[-1],14)
    pygame.draw.rect(screen,(65,115,155),(0,85,MAP_W,HEIGHT-85),2)

def draw_inventory():
    pygame.draw.rect(screen,PANEL,panel,border_radius=12); pygame.draw.rect(screen,(75,88,110),panel,2,border_radius=12)
    draw_text('TOWER COLLECTION',755,108,GOLD,BIG); draw_text(f'Luck: +{int(current_luck()*100)}%',755,136,(210,170,255),SMALL)
    for i,r in enumerate(RARITIES):
        y=151+i*16
        if y+15>391: break
        col=DATA[r]['color']; row=pygame.Rect(752,y,215,18)
        pygame.draw.rect(screen,PANEL2,row,border_radius=5); pygame.draw.rect(screen,GOLD if selected==r else col,row,2 if selected==r else 1,border_radius=5)
        pygame.draw.circle(screen,col,(765,y+9),5); draw_text(r,778,y+1,col,SMALL); draw_text(f'x{inventory[r]}',920,y+1,WHITE,SMALL)
    draw_text('BOOSTER INVENTORY',755,396,(210,170,255),FONT)
    draw_text(f'PLACED: {len(booster_towers)}/{MAX_BOOSTERS}',755,416,WHITE,SMALL)
    for i,name in enumerate(BOOSTER_TYPES):
        y=430+i*13
        col=BOOSTER_COLORS[name]
        row=pygame.Rect(752,y,215,12)
        pygame.draw.rect(screen,PANEL2,row,border_radius=4)
        pygame.draw.rect(screen,GOLD if selected_booster==name else col,row,1 if selected_booster!=name else 2,border_radius=4)
        draw_text(name,758,y,col,SMALL); draw_text(f'x{booster_inventory[name]}',930,y,WHITE,SMALL)
    labels=[(delete_mode_btn,'REMOVE',(150,65,65)),(merge_btn,'MERGE',(43,116,83)),(merge_all_btn,'MERGE ALL',(35,135,95)),(roll_max_btn,'ROLL MAX',(130,95,35)),(sell_btn,'SELL',(125,50,58)),(upgrade_damage_btn,'DMG +5',(55,82,130)),(discount_btn,'DISCOUNT',(65,105,90)),(save_btn,'SAVE',(65,70,90))]
    for rect,label,col in labels:
        pygame.draw.rect(screen,col,rect,border_radius=5)
        draw_text(label,rect.x+8,rect.y+5,WHITE,SMALL)
    pygame.draw.rect(screen,(90,65,130),booster_roll_btn,border_radius=5); pygame.draw.rect(screen,(205,160,255),booster_roll_btn,1,border_radius=5); draw_text('BOOSTER ROLL (500)',780,612,(235,210,255),SMALL)
    pygame.draw.rect(screen,(115,100,45),buy_luck_btn,border_radius=5); pygame.draw.rect(screen,GOLD,buy_luck_btn,1,border_radius=5); draw_text(f'LUCK +5% / 1000G  ({int(permanent_luck*100)}%)',765,654,GOLD,SMALL)

def draw_ui():
    pygame.draw.rect(screen,PANEL,(0,0,WIDTH,85)); pygame.draw.rect(screen,(48,70,115),roll_btn,border_radius=8); pygame.draw.rect(screen,(45,105,75),wave_btn,border_radius=8)
    pygame.draw.rect(screen,GOLD,roll_btn,2,border_radius=8); pygame.draw.rect(screen,GREEN,wave_btn,2,border_radius=8)
    draw_text(f'ROLL ({roll_cost})',45,31,GOLD); draw_text('START WAVE',198,31); draw_text(f'GOLD: {money}',365,19,GOLD); draw_text(f'BASE HP: {base_hp}',365,49); draw_text(f'WAVE: {wave}',565,19,CYAN); draw_text(f'KILLS: {kills}',565,49); draw_text(f'TOWERS: {len(towers)}/{MAX_TOWERS}',565,68,WHITE,SMALL); draw_text(f'{difficulty} +{int(difficulty_bonus()*100)}%',18,68,CYAN,SMALL); draw_text(f'MAP: {selected_map} ({MAPS[selected_map]["rank"]})',190,68,CYAN,SMALL); pygame.draw.rect(screen,(65,115,55),cash_roll_btn,border_radius=8); pygame.draw.rect(screen,(130,255,120),cash_roll_btn,2,border_radius=8); draw_text('CASH FARM',850,23,(255,220,130),SMALL); draw_text('ROLL (200)',855,42,(255,130,130),SMALL)
    skip_col=(100,65,35) if wave_active else (55,55,65); pygame.draw.rect(screen,skip_col,skip_wave_btn,border_radius=7); pygame.draw.rect(screen,(255,200,90) if wave_active else (100,100,120),skip_wave_btn,2,border_radius=7); draw_text('SKIP',skip_wave_btn.x+38,skip_wave_btn.y+16,(255,225,150) if wave_active else (155,155,165),SMALL)
    pygame.draw.rect(screen,(55,75,115),speed_btn,border_radius=8); pygame.draw.rect(screen,CYAN,speed_btn,2,border_radius=8); speed_label=SMALL.render(f'SPEED {game_speed}X',True,CYAN); screen.blit(speed_label,speed_label.get_rect(center=speed_btn.center))
    pygame.draw.rect(screen,(110,45,70),sacrifice_btn,border_radius=5); pygame.draw.rect(screen,(255,120,150),sacrifice_btn,1,border_radius=5); draw_text(f'SACRIFICE 3 INFINITY | ESSENCE: {deep_dark_essence}',sacrifice_btn.x+7,sacrifice_btn.y+5,(255,175,190),SMALL)
    pygame.draw.rect(screen,(65,45,120),buy_dpd_luck_btn,border_radius=5); pygame.draw.rect(screen,(190,130,255),buy_dpd_luck_btn,1,border_radius=5); draw_text(f'DPD LUCK +5% / 1 ESS ({int(dpd_luck*100)}%)',buy_dpd_luck_btn.x+7,buy_dpd_luck_btn.y+5,(210,170,255),SMALL)
    pygame.draw.rect(screen,(75,30,115),dk_upgrade_menu_btn,border_radius=6); pygame.draw.rect(screen,(205,135,255),dk_upgrade_menu_btn,2,border_radius=6); draw_text('ASCENSIONS',dk_upgrade_menu_btn.x+8,dk_upgrade_menu_btn.y+6,(225,185,255),SMALL)
    if ultra_unit_unlocked: pygame.draw.rect(screen,(75,25,125),eclipse_upgrade_menu_btn,border_radius=6); pygame.draw.rect(screen,(205,135,255),eclipse_upgrade_menu_btn,2,border_radius=6); draw_text('ECLIPSE EVOLUTIONS',eclipse_upgrade_menu_btn.x+8,eclipse_upgrade_menu_btn.y+6,(225,185,255),SMALL)
    if msg_time>0: draw_text(msg,20,96,GOLD)
    if selected:
        d=DATA[selected]; draw_text(f'SELECTED: {selected}',20,123,d['color']); draw_text(f'DMG {d["damage"]+damage_bonus} | RANGE {d["range"]}',20,146)
        mx,my=pygame.mouse.get_pos()
        if mx<MAP_W and my>90: pygame.draw.circle(screen,d['color'],(mx,my),d['range'],1)
    if roll_anim>0:
        box=pygame.Rect(240,245,270,120); pygame.draw.rect(screen,(25,30,44),box,border_radius=14); pygame.draw.rect(screen,GOLD,box,3,border_radius=14)
        draw_text('RNG ROLL...',320,260,GOLD,BIG); draw_text(roll_result,350,310,DATA[roll_result]['color'],BIG)
    if boss_wave and wave_active: draw_text('BOSS WAVE!',460,100,RED,BIG)
    if any(e.boss for e in enemies):
        boss=next(e for e in enemies if e.boss); bar=pygame.Rect(180,91,400,18)
        pygame.draw.rect(screen,(50,15,20),bar); pygame.draw.rect(screen,RED,(bar.x,bar.y,bar.width*max(0,boss.hp/boss.maxhp),bar.height)); pygame.draw.rect(screen,GOLD,bar,2); draw_text('BOSS HP',320,112,GOLD,SMALL)
    if selected_booster:
        draw_text(f'BOOSTER SELECTED: {selected_booster} | click map to place',20,170,BOOSTER_COLORS[selected_booster],SMALL)
        mx,my=pygame.mouse.get_pos()
        if mx<MAP_W and my>90: pygame.draw.circle(screen,BOOSTER_COLORS[selected_booster],(mx,my),125,1)
    draw_inventory()
    if cutscene_timer>0:
        overlay=pygame.Surface((WIDTH,HEIGHT),pygame.SRCALPHA); overlay.fill((8,8,20,190)); screen.blit(overlay,(0,0))
        rendered=BIG.render(cutscene_title,True,cutscene_color); screen.blit(rendered,rendered.get_rect(center=(WIDTH//2,HEIGHT//2-10)))
        draw_text('RARITY EVOLUTION!',WIDTH//2-95,HEIGHT//2+30,GOLD)
    if game_over:
        overlay=pygame.Surface((WIDTH,HEIGHT),pygame.SRCALPHA); overlay.fill((0,0,0,190)); screen.blit(overlay,(0,0))
        screen.blit(BIG.render('VICTORY!' if wave>=(100 if selected_map=='Ultra Hard' else 50) and base_hp>0 else 'GAME OVER',True,GREEN if wave>=(100 if selected_map=='Ultra Hard' else 50) and base_hp>0 else RED),(405,285)); draw_text(f'Wave {wave} | Kills {kills}',420,330)


def draw_main_menu():
    screen.fill((10,13,24))
    # animated-feeling star field is deterministic and static
    rng=random.Random(8)
    for _ in range(110):
        x=rng.randrange(WIDTH); y=rng.randrange(HEIGHT); r=rng.choice([1,1,2])
        pygame.draw.circle(screen,(45,65,95),(x,y),r)
    title=BIG.render('RNG TOWER DEFENSE',True,(120,220,255))
    screen.blit(title,title.get_rect(center=(WIDTH//2,150)))
    subtitle=FONT.render('ROLL • MERGE • DEFEND',True,(180,195,220))
    screen.blit(subtitle,subtitle.get_rect(center=(WIDTH//2,198)))
    buttons=[(menu_continue,'CONTINUE',(40,120,85)),(menu_new,'NEW GAME',(50,90,155)),(menu_slots,'SAVE SLOTS',(125,85,40)),(menu_maps,'MAP INFO',(70,100,145)),(menu_exit,'EXIT',(120,45,55))]
    for rect,label,col in buttons:
        pygame.draw.rect(screen,col,rect,border_radius=12); pygame.draw.rect(screen,(210,230,255),rect,2,border_radius=12)
        txt=FONT.render(label,True,WHITE); screen.blit(txt,txt.get_rect(center=rect.center))
    pygame.draw.rect(screen,(40,55,78),menu_difficulty,border_radius=10); pygame.draw.rect(screen,CYAN,menu_difficulty,2,border_radius=10)
    dtext=FONT.render(f'DIFFICULTY: {difficulty}  (+{int(difficulty_bonus()*100)}%)',True,WHITE); screen.blit(dtext,dtext.get_rect(center=menu_difficulty.center))
    draw_text(f'Slots: 1-5 | Current: {current_slot}',330,665,(135,155,180),SMALL)
    pygame.display.flip()


def draw_map_info():
    screen.fill((10,13,24))
    title=BIG.render('MAP INFORMATION',True,(120,220,255)); screen.blit(title,title.get_rect(center=(WIDTH//2,120)))
    descriptions={
        'Green Valley':'A beginner-friendly map with weaker enemies and a forgiving start.',
        'Frozen Kingdom':'Winter map. Enemies are tougher and have increased strength.',
        'Volcanic Lands':'Hard map with much stronger enemies and challenging waves.',
        'Void Realm':'Super Hard map. Extremely powerful enemies and demanding waves.',
        'Ultra Hard':'Ultra Hard map: enemy scaling is x2.5 (+150%), increasing enemy strength and wave pressure.'
    }
    ranks={'Easy':(45,135,80),'Medium':(40,100,150),'Hard':(145,80,35),'Super Hard':(115,45,125)}
    for i,name in enumerate(MAPS):
        info=MAPS[name]; y=190+i*92
        rect=pygame.Rect(115,y,770,76)
        pygame.draw.rect(screen,(23,31,48),rect,border_radius=10)
        pygame.draw.rect(screen,ranks[info['rank']],rect,3,border_radius=10)
        heading=FONT.render(f"{name}  |  {info['rank'].upper()}  |  Enemy strength x{info['enemy_mult']:.2f}",True,WHITE)
        screen.blit(heading,(rect.x+18,rect.y+10))
        detail=SMALL.render(descriptions.get(name,''),True,(185,200,220))
        screen.blit(detail,(rect.x+18,rect.y+43))
    pygame.draw.rect(screen,(90,75,100),map_info_back,border_radius=10)
    pygame.draw.rect(screen,(220,220,240),map_info_back,2,border_radius=10)
    backtxt=FONT.render('BACK',True,WHITE); screen.blit(backtxt,backtxt.get_rect(center=map_info_back.center))
    pygame.display.flip()

def draw_map_select():
    screen.fill((10,13,24))
    title=BIG.render('SELECT MAP',True,(120,220,255)); screen.blit(title,title.get_rect(center=(WIDTH//2,135)))
    subtitle=FONT.render('Click a map to select it, then press PLAY MAP',True,(180,195,220)); screen.blit(subtitle,subtitle.get_rect(center=(WIDTH//2,170)))
    map_names=list(MAPS)
    for i,name in enumerate(map_names):
        rect=map_select_buttons[i]; info=MAPS[name]; rank=info['rank']
        colors={'Easy':(45,125,80),'Medium':(40,100,150),'Hard':(145,80,35),'Super Hard':(115,45,125),'Ultra Hard':(160,25,45)}
        col=colors[rank]; pygame.draw.rect(screen,col,rect,border_radius=12)
        border=(255,230,90) if name==map_menu_selection else (210,230,255)
        pygame.draw.rect(screen,border,rect,3 if name==map_menu_selection else 2,border_radius=12)
        marker='  [SELECTED]' if name==map_menu_selection else ''
        txt=FONT.render(f'{name}   |   {rank.upper()}   |   Enemy strength x{info["enemy_mult"]:.2f}{marker}',True,WHITE); screen.blit(txt,txt.get_rect(center=rect.center))
    pygame.draw.rect(screen,(45,125,80),map_select_start,border_radius=10); pygame.draw.rect(screen,(220,230,240),map_select_start,2,border_radius=10)
    txt=FONT.render('PLAY MAP',True,WHITE); screen.blit(txt,txt.get_rect(center=map_select_start.center))
    pygame.draw.rect(screen,(90,75,100),map_select_back,border_radius=10); pygame.draw.rect(screen,(220,220,240),map_select_back,2,border_radius=10)
    txt=FONT.render('BACK',True,WHITE); screen.blit(txt,txt.get_rect(center=map_select_back.center))
    pygame.display.flip()

def draw_slot_menu():
    screen.fill((10,13,24))
    if slot_mode=='action':
        t=BIG.render(f'SLOT {slot_selected}',True,(120,220,255)); screen.blit(t,t.get_rect(center=(WIDTH//2,210)))
        filename=slot_filename(slot_selected); exists=os.path.isfile(filename)
        info='SLOT CONTAINS SAVE' if exists else 'EMPTY SLOT'
        draw_text(info,WIDTH//2-65,270,(180,200,220))
        for rect,label,col in [(slot_save_action,'SAVE HERE',(40,120,85)),(slot_load_action,'LOAD SLOT',(125,85,40)),(slot_action_back,'BACK',(90,75,100))]:
            pygame.draw.rect(screen,col,rect,border_radius=10); pygame.draw.rect(screen,(220,230,245),rect,2,border_radius=10)
            txt=FONT.render(label,True,WHITE); screen.blit(txt,txt.get_rect(center=rect.center))
        pygame.display.flip(); return
    t=BIG.render('SAVE SLOTS',True,(120,220,255)); screen.blit(t,t.get_rect(center=(WIDTH//2,150)))
    for i,rect in enumerate(slot_buttons,1):
        filename=slot_filename(i); exists=os.path.isfile(filename); info='EMPTY SLOT'
        if exists:
            try:
                with open(filename,'r',encoding='utf8') as f: data=json.load(f)
                info=f"Wave {data.get('wave',0)} | Gold {data.get('money',0)} | {data.get('difficulty','Normal')}"
            except (OSError,ValueError,TypeError): info='Save file unreadable'
        col=(50,115,80) if exists else (55,65,85)
        pygame.draw.rect(screen,col,rect,border_radius=10); pygame.draw.rect(screen,(210,230,255),rect,2,border_radius=10)
        label=FONT.render(f'SLOT {i}  —  {info}',True,WHITE); screen.blit(label,label.get_rect(center=rect.center))
    pygame.draw.rect(screen,(90,75,100),slot_back,border_radius=10); pygame.draw.rect(screen,(220,220,240),slot_back,2,border_radius=10)
    backtxt=FONT.render('BACK',True,WHITE); screen.blit(backtxt,backtxt.get_rect(center=slot_back.center))
    pygame.display.flip()

running=True
while running:
    dt=min(clock.tick(60)/1000,.05)
    if msg_time>0: msg_time-=dt
    if cutscene_timer>0: cutscene_timer=max(0,cutscene_timer-dt)
    if roll_anim>0:
        roll_anim-=dt; roll_tick-=dt
        if roll_tick<=0 and roll_anim>0: roll_result=random.choice(RARITIES); roll_tick=.075
        if roll_anim<=0: roll_result=roll_final; say(f'You rolled: {roll_final}!',3)
    for event in pygame.event.get():
        if event.type==pygame.QUIT: running=False
        if event.type==pygame.KEYDOWN and event.key==pygame.K_F11:
            FULLSCREEN = not FULLSCREEN
            flags = pygame.SCALED | pygame.FULLSCREEN if FULLSCREEN else 0
            screen = pygame.display.set_mode((WIDTH, HEIGHT), flags)
        if state in ('menu','slots','slot_action','map_info') and event.type==pygame.MOUSEBUTTONDOWN:
            mx,my=event.pos
            if state=='map_info':
                if map_info_back.collidepoint(mx,my): state='menu'
                continue
            if state=='slots':
                if slot_back.collidepoint(mx,my): state='menu'; slot_mode=None
                else:
                    chosen=next((i for i,rect in enumerate(slot_buttons,1) if rect.collidepoint(mx,my)),None)
                    if chosen is not None: slot_selected=chosen; slot_mode='action'; state='slot_action'
                continue
            if state=='slot_action':
                if slot_action_back.collidepoint(mx,my): state='slots'; slot_mode='manage'
                elif slot_save_action.collidepoint(mx,my):
                    if save_game(slot_selected): state='menu'; slot_mode=None
                elif slot_load_action.collidepoint(mx,my):
                    # Do not wipe the current game if the chosen slot is empty/corrupt.
                    if load_game(slot_selected):
                        towers.clear(); enemies.clear(); bullets.clear(); particles.clear(); craters.clear()
                        for saved in pending_towers:
                            if isinstance(saved,dict) and saved.get('rarity') in DATA:
                                try:
                                    sx=float(saved.get('x',100)); sy=float(saved.get('y',100))
                                    if can_place(sx,sy) and len(towers)<MAX_TOWERS: towers.append(Tower(sx,sy,saved['rarity'],saved.get('unit')))
                                except (ValueError,TypeError): pass
                        booster_towers.clear()
                        for sb in pending_boosters:
                            if isinstance(sb,dict) and sb.get('type') in BOOSTER_TYPES:
                                try:
                                    bx=float(sb.get('x',100)); by=float(sb.get('y',100))
                                    if can_place(bx,by) and len(booster_towers)<MAX_BOOSTERS: booster_towers.append(BoosterTower(bx,by,sb['type']))
                                except (ValueError,TypeError): pass
                        state='game'
                    else: state='slot_action'
                continue
            if menu_continue.collidepoint(mx,my):
                state='game'; say('Welcome back!')
            elif menu_new.collidepoint(mx,my):
                state='maps'
            elif menu_slots.collidepoint(mx,my):
                slot_mode='manage'; state='slots'; say('Choose a save slot (1-5).')
            elif menu_maps.collidepoint(mx,my):
                state='map_info'
            elif menu_exit.collidepoint(mx,my):
                running=False
            elif menu_difficulty.collidepoint(mx,my):
                difficulty=difficulty_order[(difficulty_order.index(difficulty)+1)%len(difficulty_order)]
                say(f'Difficulty set to {difficulty}!')
        if state=='maps' and event.type==pygame.MOUSEBUTTONDOWN:
            mx,my=event.pos
            if map_select_back.collidepoint(mx,my): state='menu'
            elif map_select_start.collidepoint(mx,my):
                selected_map=map_menu_selection; PATH=MAPS[selected_map]['path']; map_enemy_mult=MAPS[selected_map]['enemy_mult']
                money=300; base_hp=25; wave=0; kills=0; inventory={r:0 for r in RARITIES}; towers.clear(); enemies.clear(); bullets.clear(); particles.clear(); craters.clear(); eclipse_effects.clear(); wave_active=False; to_spawn=0; boss_wave=False; game_over=False; selected=None; damage_bonus=0; shop_level=0; roll_cost=50; permanent_luck=0.0; dpd_luck=0.0; deep_dark_essence=0; dk_upgrade_level=0; dd_ascensions={'Dark Knight':0,'Abyss Warden':0,'Void Monarch':0}; ultra_unit_unlocked=False; eclipse_fusion_tokens=0; eclipse_upgrade_level=0; booster_luck=0.0; booster_rolls_left=0; pending_towers=[]; pending_boosters=[]; booster_inventory={name:0 for name in BOOSTER_TYPES}; booster_towers.clear(); selected_booster=None; delete_mode=False; state='game'; say(f'New game started on {selected_map}!')
            else:
                picked=next((i for i,r in enumerate(map_select_buttons) if r.collidepoint(mx,my)),None)
                if picked is not None: map_menu_selection=list(MAPS)[picked]
        if state=='game' and event.type==pygame.KEYDOWN and event.key==pygame.K_ESCAPE: state='menu'; save_game()
        if state=='dk_upgrade' and event.type==pygame.MOUSEBUTTONDOWN:
            mx,my=event.pos
            if dk_upgrade_back_btn.collidepoint(mx,my): state='game'
            elif 200<=my<=440 and mx<430: ascension_target=('Dark Knight','Abyss Warden','Void Monarch')[min(2,max(0,(my-225)//78))]; say(f'Selected {ascension_target} for ascension')
            elif dk_upgrade_buy_btn.collidepoint(mx,my): upgrade_dark_knight(ascension_target)
            elif dd_fusion_btn.collidepoint(mx,my): fuse_deep_dark_ascensions()
        if state=='eclipse_upgrade' and event.type==pygame.MOUSEBUTTONDOWN:
            mx,my=event.pos
            if eclipse_upgrade_back_btn.collidepoint(mx,my): state='game'
            elif eclipse_upgrade_buy_btn.collidepoint(mx,my): buy_eclipse_upgrade()
        if state=='game' and event.type==pygame.MOUSEBUTTONDOWN and not game_over:
            mx,my=event.pos
            if dk_upgrade_menu_btn.collidepoint(mx,my):
                state='dk_upgrade'
                continue
            if ultra_unit_unlocked and eclipse_upgrade_menu_btn.collidepoint(mx,my):
                state='eclipse_upgrade'
                continue
            if speed_btn.collidepoint(mx,my):
                game_speed=speed_levels[(speed_levels.index(game_speed)+1)%len(speed_levels)]
                say(f'Game speed: {game_speed}x')
            elif roll_btn.collidepoint(mx,my): roll_one()
            elif wave_btn.collidepoint(mx,my): start_wave()
            elif skip_wave_btn.collidepoint(mx,my): skip_wave_spawn_all()
            elif merge_btn.collidepoint(mx,my): merge()
            elif merge_all_btn.collidepoint(mx,my): merge_all()
            elif roll_max_btn.collidepoint(mx,my): roll_max()
            elif sell_btn.collidepoint(mx,my): sell()
            elif upgrade_damage_btn.collidepoint(mx,my): buy_damage()
            elif discount_btn.collidepoint(mx,my): buy_discount()
            elif save_btn.collidepoint(mx,my): save_game()
            elif cash_roll_btn.collidepoint(mx,my): cash_farm_roll()
            elif booster_roll_btn.collidepoint(mx,my): roll_booster()
            elif buy_luck_btn.collidepoint(mx,my): buy_luck()
            elif sacrifice_btn.collidepoint(mx,my): sacrifice_infinity()
            elif buy_dpd_luck_btn.collidepoint(mx,my): buy_dpd_luck()
            elif delete_mode_btn.collidepoint(mx,my): delete_mode=not delete_mode; say('Removal mode ON' if delete_mode else 'Removal mode OFF')
            elif panel.collidepoint(mx,my):
                for bi,name in enumerate(BOOSTER_TYPES):
                    if pygame.Rect(752,430+bi*13,215,12).collidepoint(mx,my):
                        selected_booster=name; selected=None; say(f'Selected booster: {name}'); break
                else:
                    for i,r in enumerate(RARITIES):
                        row_y=151+i*16
                        if row_y+15<=391 and pygame.Rect(752,row_y,215,18).collidepoint(mx,my): selected=r; selected_booster=None; say(f'Selected {r}')
            elif mx<MAP_W and delete_mode:
                bhit=next((b for b in reversed(booster_towers) if math.hypot(b.x-mx,b.y-my)<30),None)
                hit=next((t for t in reversed(towers) if math.hypot(t.x-mx,t.y-my)<30),None)
                if bhit: booster_towers.remove(bhit); booster_inventory[bhit.kind]+=1; say(f'{bhit.kind} removed!')
                elif hit: towers.remove(hit); money+=max(15,int(DATA[hit.rarity]['damage']*.45)); say(f'{hit.rarity} removed/refunded!')
                else: say('Click a placed tower or booster to remove it')
            elif selected_booster and mx<MAP_W and can_place(mx,my):
                if len(booster_towers)>=MAX_BOOSTERS: say(f'Booster limit reached: {MAX_BOOSTERS}!')
                elif booster_inventory[selected_booster]>0:
                    booster_towers.append(BoosterTower(mx,my,selected_booster)); booster_inventory[selected_booster]-=1; say(f'{selected_booster} placed!'); selected_booster=None
                else: say('You do not own this booster!')
            elif selected and mx<MAP_W and can_place(mx,my):
                if len(towers)>=MAX_TOWERS: say(f'Tower limit reached: {MAX_TOWERS}!')
                elif inventory[selected]>0:
                    if selected=='Deep Dark' and all(any(t.unit_name==n for t in towers) for n in ('Dark Knight','Abyss Warden','Void Monarch')) and not (ultra_unit_unlocked and not any(t.unit_name=='Eclipse Sovereign' for t in towers)):
                        say('All unique Deep Dark units are already placed!')
                    else:
                        try:
                            new_tower=Tower(mx,my,selected)
                            if new_tower.unit_name in ('Time Breaker','Dark Knight','Abyss Warden','Void Monarch','Eclipse Sovereign') and any(t.unit_name==new_tower.unit_name for t in towers):
                                say(f'Only one {new_tower.unit_name} can be placed at a time!')
                            else:
                                towers.append(new_tower); inventory[selected]-=1
                                if new_tower.unit_name=='Eclipse Sovereign' and eclipse_fusion_tokens>0: eclipse_fusion_tokens-=1
                                say(f'{new_tower.unit_name} tower placed!'); selected=None
                        except ValueError as exc: say(str(exc))
                else: say('You do not own this tower!')
            elif mx<MAP_W and selected: say('Cannot place tower there!')
    game_dt=dt*game_speed if state=='game' else dt
    if state=='game' and wave_active and not game_over:
        spawn_timer+=game_dt
        if to_spawn>0 and spawn_timer>=1.15:
            enemies.append(Enemy(boss=boss_wave and to_spawn==1)); to_spawn-=1; spawn_timer=0
    if state=='game':
        for e in enemies[:]:
            if not e.update(game_dt) and e in enemies: enemies.remove(e)
        for t in towers: t.update(game_dt)
        for b in bullets[:]:
            if not b.update(game_dt) and b in bullets: bullets.remove(b)
        for e in enemies[:]:
            if e.hp<=0:
                enemies.remove(e)
                gold_boost=1.15 if any(b.kind=='Gold Beacon' and math.hypot(b.x-e.x,b.y-e.y)<=b.radius for b in booster_towers) else 1.0
                money+=int(e.reward*gold_boost); kills+=1
                if e.boss: say(('FINAL BOSS DEFEATED! GAME WON!' if wave>=50 else 'BOSS DEFEATED! +200 BONUS GOLD!')); money+=int(200*difficulty_scale())
                if e.boss and wave>=(100 if selected_map=='Ultra Hard' else 50): game_over=True; wave_active=False; victory_wave=100 if selected_map=='Ultra Hard' else 50; say(f'YOU BEAT WAVE {victory_wave}! VICTORY!',8)
        for c in craters[:]:
            if not c.update(game_dt) and c in craters: craters.remove(c)
        for p in particles[:]:
            if not p.update(game_dt) and p in particles: particles.remove(p)
        for fx in eclipse_effects[:]:
            if not fx.update(game_dt) and fx in eclipse_effects: eclipse_effects.remove(fx)
        if wave_active and to_spawn==0 and not enemies: wave_active=False; wave_bonus=int(50*difficulty_scale()); money+=wave_bonus; say(f'Wave {wave} complete! +{wave_bonus} gold')
        if base_hp<=0: game_over=True
        draw_background()
        for c in craters: c.draw()
        for b in booster_towers: b.draw()
        for t in towers: t.draw()
        for e in enemies: e.draw()
        for b in bullets: b.draw()
        for p in particles: p.draw()
        for fx in eclipse_effects: fx.draw()
        draw_ui(); pygame.display.flip()
        if state=='dk_upgrade': draw_dark_knight_upgrade_menu()
    else:
        if state=='menu':
            draw_main_menu()
        elif state=='maps':
            draw_map_select()
        elif state=='map_info':
            draw_map_info()
        elif state in ('slots','slot_action'):
            draw_slot_menu()
        elif state=='dk_upgrade':
            draw_background();
            for c in craters: c.draw()
            for b in booster_towers: b.draw()
            for t in towers: t.draw()
            for e in enemies: e.draw()
            for b in bullets: b.draw()
            for p in particles: p.draw()
            draw_ui(); draw_dark_knight_upgrade_menu()
        elif state=='eclipse_upgrade':
            draw_background()
            for c in craters: c.draw()
            for b in booster_towers: b.draw()
            for t in towers: t.draw()
            for e in enemies: e.draw()
            for b in bullets: b.draw()
            for p in particles: p.draw()
            draw_ui(); draw_eclipse_upgrade_menu()
pygame.quit()
