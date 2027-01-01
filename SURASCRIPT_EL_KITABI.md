# SuraScript El Kitabı

Komut adları ve parametreler doğrudan SuraScript kodundan alındı. Örnekler motorda denendi; denenemeyenlerin yanında not var. Örneğin hatasız çalışması, oyunda istediğin sonucu verdiğini göstermez.

## Yazım kuralları

- Komut iki biçimde yazılır: `.komut/p1/p2` ya da `.komut p1, p2`.
- `/` biçiminde virgül parametre ayırmaz: `.x/a,b` tek parametredir.
- `/` biçiminde içinde `/` olan dosya yolunu tırnağa al: `.data.image/hero/"assets/hero.png"`.
- `[...]` içindeki parametre yazılmayabilir.
- Açıklama satırı `//` ya da `#` ile başlar.
- Değişken: `VAR $can = 100`, sonra `$can = $can + 5`.
- Akış: `LABEL ad`, `GOTO ad`, `IF $can <= 0 GOTO ad`, `CALL ad`, `RETURN`.
- Bekleme: `SLEEP 1000` (milisaniye). Bitirme: `EXIT`.
- `.gameplay.add.<para_adi>/miktar` biçiminde kendi para birimini kullanabilirsin.
- Otomatik onarıma güvenme: yanlış komutu başka bir komuta çevirebilir.

## Komutlar

### 3d

- `.3d.data/key/val`: 3D veri deposuna anahtar-değer yazar. Örnek: `.3d.data/w/10` Aynısı: `.data.3d`, `.surascript.3d.data`

### action

- `.action.payload.throw/source_id/target_id[/payload_type]`: Mini savaş: kaynaktan hedefe cisim fırlatır (varsayılan tür: kaka). Örnek: `.action.payload.throw/source1/target1`

### ai

- `.ai.ask[/message][/result_var][/system_prompt][/fallback]`: Yapay zekâya soru sorar, cevabı değişkene yazar. Örnek: `.ai.ask` Aynısı: `.ai.chat`
- `.ai.cache.clear`: Yapay zekâ cevap önbelleğini temizler. Örnek: `.ai.cache.clear`
- `.ai.chatbot[/personality][/npc_name]`: Canlı terminal sohbet robotunu (Chatbot) başlatır. Örnek: `.ai.chatbot` Aynısı: `.ai.chat.interactive`
- `.ai.enemy.behavior[/enemy_id][/behavior]`: Düşmana davranış talimatı tanımlar. Örnek: `.ai.enemy.behavior` Aynısı: `.ai.enemy.set_behavior`
- `.ai.enemy.decide[/enemy_id][/game_context][/result_var][/fallback]`: Düşman için taktik karar aldırır, sonucu değişkene yazar. Örnek: `.ai.enemy.decide`
- `.ai.move_to/object_id/target_x/target_y`: Yapay zeka ajanını engellerden kaçırıp yürütür. Örnek: `.ai.move_to/yoldas/35/60`
- `.ai.npc.reset[/npc_id]`: NPC'nin sohbet geçmişini sıfırlar. Örnek: `.ai.npc.reset`
- `.ai.npc.say[/npc_id][/message][/result_var][/fallback]`: NPC'ye mesaj iletip hafızalı yanıtını değişkene yazar. Örnek: `.ai.npc.say/asistan/"Selam!"/yanit` Aynısı: `.ai.npc.ask`
- `.ai.npc.set_personality[/npc_id][/personality]`: NPC için özel yapay zeka kişiliği / sistem talimatı tanımlar. Örnek: `.ai.npc.set_personality/asistan/"Sen bilge bir büyücüsün"` Aynısı: `.ai.npc.personality`
- `.ai.set.navmesh/map_name`: A* navigasyon ızgarası (NavMesh) kurar. Örnek: `.ai.set.navmesh/orman`
- `.ai.status[/result_var]`: Yapay zeka motorunun aktiflik ve sağlayıcı durumunu değişkene yazar. Örnek: `.ai.status/ai_durum`

### alchemy

- `.alchemy.brew/potion_id/ingr1/ingr2/result_item`: Malzemeleri karıştırıp iksir üretir. Örnek: `.alchemy.brew/potion1/ingr1/ingr2/result_item`

### anim

- `.anim.model.crossfade/instance_id/target_anim[/duration]`: İki animasyon arasında yumuşak geçiş yapar. Örnek: `.anim.model.crossfade/hero/run/0.25` Aynısı: `.model.anim.crossfade`
- `.anim.model.get.current/instance_id[/target_var]`: Etkin animasyon adını okur. Örnek: `.anim.model.get.current/hero/aktif_anim` Aynısı: `.model.anim.get.current`
- `.anim.model.list/instance_id[/target_var]`: Modeldeki tüm animasyon kliplerini değişkene yazar. Örnek: `.anim.model.list/hero/klipler` Aynısı: `.model.anim.list`
- `.anim.model.pause/instance_id`: Animasyonu duraklatır, devam ettirir veya sıfırlar. Örnek: `.anim.model.pause/hero` Aynısı: `.model.anim.pause`
- `.anim.model.play/instance_id[/anim_name][/loop][/speed]`: 3D model animasyonunu oynatır (`.model.anim.play` eşleniği). Örnek: `.anim.model.play/hero/walk/true/1.0` Aynısı: `.model.anim.play`, `.3d.model.anim.play`, `.surascript.3d.model.anim.play`
- `.anim.model.resume/instance_id`: Duraklatılmış model animasyonunu sürdürür. Örnek: `.anim.model.resume/hero` Aynısı: `.model.anim.resume`
- `.anim.model.speed/instance_id[/speed]`: Animasyon oynatma hızını değiştirir. Örnek: `.anim.model.speed/hero/1.5` Aynısı: `.model.anim.speed`

### app

- `.app.clipboard.copy/text_or_var`: Metni panoya kopyalar. Örnek: `.app.clipboard.copy/sonuc`
- `.app.dialog.open_file[/file_filter][/target_var]`: İşletim sistemi dosya seçme penceresi açar. Örnek: `.app.dialog.open_file/*.png/secilen_resim`
- `.app.save_prefs[/args...]`: Uygulama tercihlerini prefs.json dosyasına kaydeder. Örnek: `.app.save_prefs/1/2` Aynısı: `.appdata.save_prefs`, `.surascript.appdata.save_prefs`
- `.app.tray.add/icon_name/tooltip`: Sistem tepsisine simge ekler. Örnek: `.app.tray.add/simge/Oyun`
- `.app.ui.button/x/y/width/height/text/target_label`: Ekrana GUI butonu yerleştirir. Örnek: `.app.ui.button/10/20/800/600/Merhaba/son`
- `.app.ui.checkbox/x/y/text/var_name`: İşaretlenebilir onay kutusu açar. Örnek: `.app.ui.checkbox/10/20/Merhaba/sayac`
- `.app.ui.input_box/x/y/width/var_name`: Kullanıcıdan metin girdisi alan kutu açar. Örnek: `.app.ui.input_box/10/20/800/sayac`
- `.app.ui.scrollbar/x/y/length/target_scroll`: Arayüze kaydırma çubuğu ekler. Örnek: `.app.ui.scrollbar/10/20/2/2`
- `.app.window.mode[/mode]`: Pencere ekran modunu değiştirir. Örnek: `.app.window.mode/fullscreen`
- `.app.window.opacity[/opacity]`: Pencerenin şeffaflığını ayarlar. Örnek: `.app.window.opacity`
- `.app.window.title/title`: İşletim sistemi pencere başlığını değiştirir. Örnek: `.app.window.title/Destansi Sura Oyunu`

### array

- `.array.create/array_name`: Boş bir dinamik liste/dizi oluşturur. Örnek: `.array.create/envanter` Aynısı: `.data.array.create`, `.surascript.data.array.create`
- `.array.push/array_name/item_value`: Diziye yeni bir eleman ekler. Örnek: `.array.push/envanter/Demir_Kalkan` Aynısı: `.data.array.push`, `.surascript.data.array.push`
- `.array.remove/array_name/item_value`: Belirtilen elemanı diziden siler. Örnek: `.array.remove/envanter/Demir_Kalkan` Aynısı: `.data.array.remove`, `.surascript.data.array.remove`

### assets

- `.assets.create.map/map_name[/width][/height]`: Boş bir harita matrisi oluşturur. Örnek: `.assets.create.map/zindan_1/60/30`
- `.assets.load.map/name`: Haritayı aktif sahneye yükler. Örnek: `.assets.load.map/zindan_1`
- `.assets.register.animation/name/frames_data[/fps_ticks][/color]`: Çok kareli sprite animasyonunu kaydeder. Örnek: `.assets.register.animation/run/["f1","f2"]/8/white`
- `.assets.register.map/name/map_text`: Metin tabanlı karo harita şablonunu kaydeder. Örnek: `.assets.register.map/oda1/###\n#.#\n###`
- `.assets.register.sprite/name/path_or_lines[/args...]`: Sprite görselini sisteme kaydeder. Örnek: `.assets.register.sprite/hero/"assets/hero.png"/white`

### audio

- `.audio.birds[/loop]`: Doğa/kuş atmosfer sesini başlatır. Örnek: `.audio.birds/true` Aynısı: `.audio.play.birds`, `.music.play.birds`, `.music.ambient.birds`, `.surascript.audio.birds`
- `.audio.play.3dsfx/sfx_name/x/y[/z]`: 3D uzayda konumsal (Spatial) ses çalar. Örnek: `.audio.play.3dsfx/2/10/20` Aynısı: `.music.play.3dsfx`

### behavior

- `.behavior.tree.bind/character_id[/tree_name]`: Varlığa davranış ağacı bağlar. Örnek: `.behavior.tree.bind/character1`
- `.behavior.tree.get_blackboard/character_id/key`: Kara tahta anahtarını değişkene okur. Örnek: `.behavior.tree.get_blackboard/character1/w`
- `.behavior.tree.set_blackboard/character_id/key/value[/ttl]`: Davranış ağacı kara tahtasına değer yazar. Örnek: `.behavior.tree.set_blackboard/enemy_1/alert/true`
- `.behavior.tree.status/character_id`: Karakterin davranış ağacı durumunu gösterir. Örnek: `.behavior.tree.status/character1`
- `.behavior.tree.tick/character_id[/dt]`: Bağlı davranış ağacını bir adım yürütür. Örnek: `.behavior.tree.tick/enemy_1` Aynısı: `.behavior.tree.run`
- `.behavior.tree.tick_all[/dt]`: Sahnede bağlı tüm davranış ağaçlarını günceller. Örnek: `.behavior.tree.tick_all`

### boss

- `.boss.spawn/boss_id/name/x/y[/hp][/phases]`: Çok fazlı (multi-phase) boss başlatır. Örnek: `.boss.spawn/lord/demon/50/50/2500/3` Aynısı: `.enemy.boss.spawn`

### breakwall

- `.breakwall.fake.bsod[/error_code]`: Korku oyunları için geçici ve güvenli sahte BSOD açar. Örnek: `.breakwall.fake.bsod/2.5`
- `.breakwall.mouse.hijack/x/y[/slowness]`: Fare imlecini korku atmosferi için hafifçe titretir. Örnek: `.breakwall.mouse.hijack/10/20`
- `.breakwall.read.clipboard/target_var`: Oyuncunun panodaki metnini okur (ARG bulmacaları). Örnek: `.breakwall.read.clipboard/pano_verisi`
- `.breakwall.vhs.glitch[/intensity][/rgb_shift][/scratches]`: ARG: ekrana VHS bozulma efekti verir. Örnek: `.breakwall.vhs.glitch`
- `.breakwall.window.shake[/intensity][/duration]`: İşletim sistemindeki oyun penceresini fiziksel sarsar. Örnek: `.breakwall.window.shake/15/0.8`

### bugengine

- `.bugengine.audit`: Çalışma zamanı bellek ve motor sağlığı raporu çıkarır. Örnek: `.bugengine.audit`
- `.bugengine.autoheal[/enabled]`: Hatalı komut yazıldığında otomatik onarımı açar/kapatır. Örnek: `.bugengine.autoheal/true`
- `.bugengine.heal[/target_path]`: Dosyadaki hataları otomatik onarır. Örnek: `.bugengine.heal/level1.sura`
- `.bugengine.scan[/target_path]`: Betiği eksik etiket ve sözdizimi hatalarına karşı tarar. Örnek: `.bugengine.scan/level1.sura`

### camera

- `.camera.focus/target_name[/speed]`: Kamerayı bir hedefe odaklar. Örnek: `.camera.focus/hero`
- `.camera.shake[/intensity][/duration]`: Kamerayı sarsar. Örnek: `.camera.shake`
- `.camera.zoom[/fov][/duration]`: Kamera görüş açısını (yakınlaştırma) değiştirir. Örnek: `.camera.zoom`

### camera2d

- `.camera2d.bounds/min_x/min_y/max_x/max_y`: Kameranın harita dışına çıkmasını engeller. Örnek: `.camera2d.bounds/0/0/2000/1200`
- `.camera2d.follow/target_x/target_y[/lerp]`: Kamerayı hedefe doğru yumuşak (lerp) takip ettirir. Örnek: `.camera2d.follow/400/300/0.15`
- `.camera2d.pos/x/y`: 2D kamerayı anında hedef koordinata odaklar. Örnek: `.camera2d.pos/640/360`
- `.camera2d.reset`: 2D kamerayı sıfırlar. Örnek: `.camera2d.reset`
- `.camera2d.shake[/intensity][/duration]`: Sarsıntı/darbe sarsıntısı uygular (Trauma shake). Örnek: `.camera2d.shake/8.0/0.3`
- `.camera2d.zoom[/factor][/immediate]`: Kamerayı yakınlaştırır/uzaklaştırır (1.0 = normal). Örnek: `.camera2d.zoom/1.5/true`

### chunk

- `.chunk.create/chunk_id[/x_size][/y_size][/z_size]`: 3D koordinatta yeni voksel chunk oluşturur. Örnek: `.chunk.create/c_0_0/0/0/0`
- `.chunk.generate.features/chunk_id[/trees][/flowers][/rivers]`: Otomatik bitki örtüsü ve nehir üretir. Örnek: `.chunk.generate.features/c_0_0/true/true/true`
- `.chunk.info/chunk_id`: Bellek boyutu ve poligon sayısı hakkında bilgi döner. Örnek: `.chunk.info/c_0_0`
- `.chunk.optimize.fps/chunk_id[/render_distance][/mode]`: Görüş dışı blokları GPU'dan atıp FPS korur. Örnek: `.chunk.optimize.fps/c_0_0/32/aggressive`
- `.chunk.set.biome/chunk_id[/biome]`: Chunk'ın iklim ve zemin türünü belirler. Örnek: `.chunk.set.biome/c_0_0/desert`
- `.chunk.set.render_distance/chunk_id[/distance]`: Chunk görünürlük mesafesini sınırlandırır. Örnek: `.chunk.set.render_distance/c_0_0/64`
- `.chunk.set.water_level/chunk_id[/water_level]`: Su tablası yüksekliğini ayarlar. Örnek: `.chunk.set.water_level/c_0_0/12.0`

### data

- `.data.answers/a_id/q_id/answer_text[/target_label]`: Bir soruya cevap seçeneği kaydeder. Örnek: `.data.answers/a1/q1/2` Aynısı: `.inputdata.answers`, `.surascript.inputdata.answers`
- `.data.bgm/name`: Arka plan müziği adını kayıtlı veriye yazar. Örnek: `.data.bgm/kahraman` Aynısı: `.musicdata.bgm`, `.surascript.musicdata.bgm`
- `.data.bindkeys/key/action`: Tuşu bir eyleme bağlayıp kaydeder. Örnek: `.data.bindkeys/w/zipla` Aynısı: `.inputdata.bindkeys`, `.surascript.inputdata.bindkeys`
- `.data.coin[/amount]`: Para (coin) verisini ayarlar. Örnek: `.data.coin` Aynısı: `.gameplaydata.coin`, `.surascript.gameplaydata.coin`
- `.data.decrypt.read/file_path/target_var[/passcode]`: Şifreli dosyayı çözer ve değişkene yazar. Örnek: `.data.decrypt.read/save.sav/okunan/Pass2027` Aynısı: `.decrypt.read`, `.surascript.data.decrypt.read`
- `.data.encrypt.write/file_path/data_or_var[/passcode]`: Veriyi güçlü şifreleme ile dosyaya kaydeder. Örnek: `.data.encrypt.write/save.sav/$veri/Pass2027` Aynısı: `.encrypt.write`, `.surascript.data.encrypt.write`
- `.data.enemy/enemy_id[/x][/y][/hp]`: Düşman oluşturur (konum ve can ile). Örnek: `.data.enemy/goblin` Aynısı: `.enemydata.enemy`, `.surascript.enemydata.enemy`
- `.data.enemyaitoken/token`: Düşman yapay zekâsı için token saklar. Örnek: `.data.enemyaitoken/token` Aynısı: `.enemydata.enemyaitoken`, `.surascript.enemydata.enemyaitoken`
- `.data.flag/key[/value]`: Oyun bayrağı (flag) ayarlar. Örnek: `.data.flag/w` Aynısı: `.gameplaydata.flag`, `.surascript.gameplaydata.flag`
- `.data.flag.check/flag_name/expected_value/target_label`: Değer eşleşirse belirtilen etikete atlar. Örnek: `.data.flag.check/kapi_acik/1/:giris` Aynısı: `.flag.check`, `.surascript.data.flag.check`
- `.data.flag.set/flag_name[/value]`: Global sistem bayrağını ayarlar. Örnek: `.data.flag.set/kapi_acik/1` Aynısı: `.flag.set`, `.surascript.data.flag.set`
- `.data.image/name/path`: Bir görsel yolunu adıyla saklar. Örnek: `.data.image/kahraman/"assets/kahraman.png"` Aynısı: `.imagedata.image`, `.surascript.imagedata.image`
- `.data.item/item_id[/name][/qty]`: Envanter eşyası verisi ekler. Örnek: `.data.item/item1` Aynısı: `.gameplaydata.item`, `.surascript.gameplaydata.item`
- `.data.json.parse/json_str/key_path/target_var`: JSON nesnesini değişken alanlarına böler. Örnek: `.data.json.parse/2/kayit.json/sonuc` Aynısı: `.json.parse`, `.surascript.data.json.parse`
- `.data.map/map_name`: Kayıtlı harita adını ayarlar. Örnek: `.data.map/orman` Aynısı: `.assetdata.map`, `.surascript.assetdata.map`
- `.data.memory.secure/var_name`: RAM üzerinde XOR + Shadow Memory hile koruması. Örnek: `.data.memory.secure/sayac`
- `.data.player[/hp][/max_hp][/level]`: Oyuncunun can, azami can ve seviye verisini ayarlar. Örnek: `.data.player` Aynısı: `.gameplaydata.player`, `.surascript.gameplaydata.player`
- `.data.quest/quest_id[/title][/target]`: Görev verisi ekler. Örnek: `.data.quest/quest1` Aynısı: `.gameplaydata.quest`, `.surascript.gameplaydata.quest`
- `.data.questions/q_id/question_text`: Soru metni kaydeder. Örnek: `.data.questions/q1/Soru` Aynısı: `.inputdata.questions`, `.surascript.inputdata.questions`
- `.data.sfx/name`: Ses efektini önden yükler. Örnek: `.data.sfx/kahraman` Aynısı: `.musicdata.sfx`, `.surascript.musicdata.sfx`
- `.data.sprite/name/path_or_lines`: Sprite'ı adıyla kaydeder. Örnek: `.data.sprite/kahraman/kayit.json` Aynısı: `.assetdata.sprite`, `.surascript.assetdata.sprite`
- `.data.suragl/key/value`: SuraGL ayarını kayıtlı veriye yazar. Örnek: `.data.suragl/w/10` Aynısı: `.suragl.data`, `.suragldata.suragl`, `.surascript.suragldata.suragl`
- `.data.xp[/amount]`: Tecrübe puanı verisini ayarlar. Örnek: `.data.xp` Aynısı: `.gameplaydata.xp`, `.surascript.gameplaydata.xp`

### diplomacy

- `.diplomacy.meeting.end/room_id`: Diplomasi toplantısını bitirir. Örnek: `.diplomacy.meeting.end/oda1`
- `.diplomacy.meeting.raid/raider_id/target_room_id[/action_type]`: Toplantı odasına baskın yapar. Örnek: `.diplomacy.meeting.raid/raider1/target_room1`
- `.diplomacy.meeting.start/room_id[/host_id]`: Diplomasi toplantısı başlatır. Örnek: `.diplomacy.meeting.start/oda1`

### draw2d

- `.draw2d.circle/x/y/r[/color][/fill]`: Pürüzsüz daire çizer. Örnek: `.draw2d.circle/300/200/25/#ff3366/true` Aynısı: `.draw.circle`
- `.draw2d.line/x1/y1/x2/y2[/color][/width]`: Çizgi çizer. Örnek: `.draw2d.line/0/0/200/200/#ffffff/2` Aynısı: `.draw.line`
- `.draw2d.rect/x/y/w/h[/color][/fill][/radius]`: Vektörel dikdörtgen veya yuvarlak köşe çizer. Örnek: `.draw2d.rect/50/50/200/40/#00e5ff/true/6` Aynısı: `.draw.rect`
- `.draw2d.text/x/y/text[/size][/color][/shadow]`: Donanımsal anti-aliased yazı yazar. Örnek: `.draw2d.text/50/20/"CAN: 100"/18/"white"/black` Aynısı: `.draw.text`

### enemy

- `.enemy.llm.key/api_key_or_token`: Düşman dil modeli için API anahtarı ayarlar (anahtarı koda yazıp paylaşma). Örnek: `.enemy.llm.key/2`
- `.enemy.remove/e_id`: Düşmanı oyundan kaldırır. Örnek: `.enemy.remove/ork_1`
- `.enemy.set.aggro/enemy_id[/target]`: Düşmanın öfkesini hedefe kilitler. Örnek: `.enemy.set.aggro/ork_1/player`
- `.enemy.set.fov/enemy_id[/fov_angle][/distance][/extra...]`: Düşmanın görüş konisini ayarlar. Örnek: `.enemy.set.fov/ork_1/75/18.0`
- `.enemy.set.patrol/enemy_id/x1/y1/x2/y2`: Düşmana devriye gezeceği rotayı verir. Örnek: `.enemy.set.patrol/ork_1/20/10/40/10`
- `.enemy.spawn[/args...]`: Yeni düşman birimi oluşturur. Örnek: `.enemy.spawn/ork/50/20/120/3/15`
- `.enemy.update.ai`: Tüm düşmanların yapay zekâsını bir adım günceller. Örnek: `.enemy.update.ai`

### engine

- `.engine.set.framerate[/fps]`: Hedef kare hızını ayarlar. Örnek: `.engine.set.framerate` Aynısı: `.surascriptengine.set.framerate`
- `.engine.set.resolution[/width][/height]`: Metin ekranı çözünürlüğünü ayarlar. Örnek: `.engine.set.resolution` Aynısı: `.surascriptengine.set.resolution`

### engine2d

- `.engine2d.benchmark.run`: 10 testlik 2D Engine Benchmark Center'ı çalıştırır. Örnek: `.engine2d.benchmark.run`
- `.engine2d.bg_color[/color]`: 2D arka plan rengini ayarlar. Örnek: `.engine2d.bg_color`
- `.engine2d.clear[/color]`: 2D çizim tuvalini belirtilen renkle temizler. Örnek: `.engine2d.clear/#10141e`
- `.engine2d.close`: 2D motor penceresini kapatır. Örnek: `.engine2d.close`
- `.engine2d.diagnostic.audit[/project_dir]`: 2D Diagnostic Center sağlık raporunu çıkarır. Örnek: `.engine2d.diagnostic.audit`
- `.engine2d.hitstop[/duration]`: Darbe anı dondurma (Hitstop) uygular. Örnek: `.engine2d.hitstop/0.06`
- `.engine2d.init[/width][/height][/title]`: Donanım hızlandırmalı 2D pencere açar. Örnek: `.engine2d.init/1280/720/SuraScript 2D` Aynısı: `.engine2d.window`
- `.engine2d.inspector.show[/visible]`: 2D denetçi panelini gösterir veya gizler. Örnek: `.engine2d.inspector.show`
- `.engine2d.inspector.toggle`: 2D denetçi panelini açar/kapatır. Örnek: `.engine2d.inspector.toggle`
- `.engine2d.light.add[/x][/y][/radius][/color][/intensity][/cast_shadows]`: Dinamik 2D ışık kaynağı ekler. Örnek: `.engine2d.light.add`
- `.engine2d.light.ambient[/r][/g][/b][/a]`: Ortam aydınlatma düzeyini ayarlar. Örnek: `.engine2d.light.ambient`
- `.engine2d.light.occluder/x/y/w/h`: Gerçekçi gölge kesen engel kutusu ekler. Örnek: `.engine2d.light.occluder/10/20/32/32`
- `.engine2d.physics.body.add/name[/body_type][/x][/y][/w][/h][/mass][/restitution][/ccd]`: Dikdörtgen fizik gövdesi ekler. Örnek: `.engine2d.physics.body.add/kahraman`
- `.engine2d.physics.circle.add/name[/body_type][/x][/y][/radius][/mass][/restitution]`: Dairesel fizik gövdesi ekler. Örnek: `.engine2d.physics.circle.add/top/300/120/16/1.0`
- `.engine2d.physics.debug[/enabled]`: Fizik hata ayıklama çizimini açar/kapatır. Örnek: `.engine2d.physics.debug`
- `.engine2d.physics.gravity[/gx][/gy]`: 2D fizik dünyası yerçekimi vektörünü ayarlar. Örnek: `.engine2d.physics.gravity/0/980`
- `.engine2d.physics.impulse/name[/ix][/iy]`: Fizik gövdesine anlık itki uygular. Örnek: `.engine2d.physics.impulse/kutu/150/-300`
- `.engine2d.physics.pin_joint/body_name/ax/ay[/max_dist]`: İki 2D fizik gövdesini menteşe eklemiyle bağlar. Örnek: `.engine2d.physics.pin_joint/2/2/2`
- `.engine2d.physics.raycast/ox/oy/dx/dy[/max_dist][/result_var][/ignore_body]`: 2D ışın atıp çarpan ilk nesne bilgisini döndürür. Örnek: `.engine2d.physics.raycast/2/2/1/0`
- `.engine2d.physics.spring_joint/body_a/body_b[/stiffness][/damping]`: Yay bağlantısı oluşturur. Örnek: `.engine2d.physics.spring_joint/2/2`
- `.engine2d.poll`: Pencere ve girdi olaylarını (tuş, fare) günceller. Örnek: `.engine2d.poll`
- `.engine2d.postprocess.bloom[/enable][/threshold][/intensity]`: 2D parlama (Bloom) efektini açar/ayarlar. Örnek: `.engine2d.postprocess.bloom/true/0.65/1.2`
- `.engine2d.postprocess.chromatic[/enable][/offset_px]`: Renk sapması (Chromatic Aberration) uygular. Örnek: `.engine2d.postprocess.chromatic`
- `.engine2d.postprocess.crt[/enable][/opacity]`: Retro CRT tarama çizgisi filtresi uygular. Örnek: `.engine2d.postprocess.crt`
- `.engine2d.postprocess.flash[/color][/duration][/alpha]`: Ekranda renkli parlama yapar. Örnek: `.engine2d.postprocess.flash`
- `.engine2d.postprocess.lut[/lut_name]`: Renk filtresi (LUT) seçer. Örnek: `.engine2d.postprocess.lut`
- `.engine2d.postprocess.motionblur[/enable][/decay]`: Hareket bulanıklığını ayarlar. Örnek: `.engine2d.postprocess.motionblur`
- `.engine2d.postprocess.vignette[/enable][/intensity][/color]`: Kenar karartma (Vignette) efekti ekler. Örnek: `.engine2d.postprocess.vignette/true/0.35`
- `.engine2d.render`: Çizimleri ölçekleyip VSync ile ekrana yansıtır. Örnek: `.engine2d.render` Aynısı: `.engine.render`, `.surascriptengine.render`
- `.engine2d.scene.entity.add/entity_id[/x][/y][/sprite_id][/body_name][/parent_id]`: 2D sahneye varlık ekler. Örnek: `.engine2d.scene.entity.add/entity1`
- `.engine2d.scene.entity.bind_behavior/entity_id[/tree_name]`: Sahne varlığına davranış ağacı bağlar. Örnek: `.engine2d.scene.entity.bind_behavior/entity1`
- `.engine2d.screenshot[/path]`: Sahnenin anlık ekran görüntüsünü PNG olarak kaydeder. Örnek: `.engine2d.screenshot/ekran.png`
- `.engine2d.target_fps[/fps]`: Hedef kare hızını ayarlar (30, 60, 120, 144). Örnek: `.engine2d.target_fps/60`
- `.engine2d.timescale[/timescale]`: Zaman hızını ayarlar (1 = normal). Örnek: `.engine2d.timescale` Aynısı: `.surascriptengine.set.timescale`
- `.engine2d.trail.add/trail_id[/color][/width][/lifetime]`: İz (trail) efekti tanımlar. Örnek: `.engine2d.trail.add/trail1`
- `.engine2d.trail.emit/trail_id/x/y`: İz efektine nokta ekler. Örnek: `.engine2d.trail.emit/trail1/10/20`
- `.engine2d.tween.to/target_id/attr/end_val[/duration][/easing]`: Özellikler arasında akıcı eğri geçişi başlatır. Örnek: `.engine2d.tween.to/kutu/x/500/0.6`
- `.engine2d.update`: 2D motoru bir kare günceller. Örnek: `.engine2d.update`
- `.engine2d.world.generate.cave[/width][/height][/fill_prob][/steps]`: Hücresel otomatla mağara haritası üretir. Örnek: `.engine2d.world.generate.cave`
- `.engine2d.world.generate.dungeon[/width][/height][/min_room]`: Prosedürel 2D zindan katmanı oluşturur. Örnek: `.engine2d.world.generate.dungeon`

### file

- `.file.create.folder/folder_path`: Güvenli alanda klasör oluşturur. Örnek: `.file.create.folder/kayitlar`
- `.file.read.text/filepath/var_name`: Metin dosyasını okuyup değişkene yazar. Örnek: `.file.read.text/kayit.json/sayac`
- `.file.write.json/filepath/var_or_literal`: Değişkeni veya metni JSON dosyasına yazar. Örnek: `.file.write.json/kayit.json/sonuc`

### fps

- `.fps.aim.ads/weapon_id[/zoom][/speed_sec]`: Dürbün açma (Aim Down Sights - ADS) moduna geçer. Örnek: `.fps.aim.ads/m4/1.3/0.2`
- `.fps.ballistics.drop/weapon_id[/drop_rate]`: Mesafeye bağlı mermi düşüşünü (Drop) ayarlar. Örnek: `.fps.ballistics.drop/sniper/0.05`
- `.fps.ballistics.penetration/weapon_id[/thickness]`: Merminin nesneleri delip geçme kalınlığı. Örnek: `.fps.ballistics.penetration/sniper/30.0`
- `.fps.camera.bobbing[/intensity][/speed]`: Yürürken kafa sallama (Head Bobbing) efekti. Örnek: `.fps.camera.bobbing/1.0/1.2`
- `.fps.crosshair.style[/style][/color][/dynamic]`: Nişangah şeklini ve rengini ayarlar. Örnek: `.fps.crosshair.style/cross/green/true` Aynısı: `.fps.crosshair`, `.fps.weapon.crosshair`
- `.fps.damage.indicator[/enabled][/duration]`: Hasar alındığında kırmızı yön oku çıkarır. Örnek: `.fps.damage.indicator/true/0.8`
- `.fps.hitbox.multiplier[/zone][/multiplier]`: Vücut bölgesine göre hasar çarpanını ayarlar. Örnek: `.fps.hitbox.multiplier/head/2.5`
- `.fps.recoil.set[/args...]`: Namlu sekme ve toparlanma profilini ayarlar. Örnek: `.fps.recoil.set/m4/2.4/0.8/5.0` Aynısı: `.fps.recoil`, `.fps.weapon.recoil`
- `.fps.spread.set/weapon_id[/move_spread][/stand_spread]`: Mermi dağılım konisi açısını belirler. Örnek: `.fps.spread.set/m4/1.2/3.0`

### gameplay

- `.gameplay.add.buff/buff_name[/duration]`: Geçici güçlendirme/zayıflatma uygular. Örnek: `.gameplay.add.buff/Hizlanma/10s`
- `.gameplay.add.coin/amount`: Cüzdana altın/para ekler (Eksi değer para düşer). Örnek: `.gameplay.add.coin/150`
- `.gameplay.add.item/item_id[/name][/item_type][/qty]`: Envantere belirtilen eşyadan ekler. Örnek: `.gameplay.add.item/d_kilic/Demir Kilic/weapon/1`
- `.gameplay.add.xp/amount`: Tecrübe puanı ekler; bar dolunca seviye atlatır. Örnek: `.gameplay.add.xp/500`
- `.gameplay.heal/amount`: Canı artırır (Maksimum sınırı aşmaz). Örnek: `.gameplay.heal/35`
- `.gameplay.load.save[/filepath]`: Kayıtlı oyunu dosyadan yükler. Örnek: `.gameplay.load.save` (önce kayıtlı dosya gerekir)
- `.gameplay.log/msg`: Konsola veya geliştirici günlüğüne yazar. Örnek: `.gameplay.log/Zindan acildi.`
- `.gameplay.remove.buff/buff_name`: Aktif güçlendirmeyi vaktinden önce kaldırır. Örnek: `.gameplay.remove.buff/Hizlanma`
- `.gameplay.remove.item/item_id[/qty]`: Envanterden eşyayı eksiltir. Örnek: `.gameplay.remove.item/saglik_iksiri/1`
- `.gameplay.save[/filepath]`: Mevcut oyun durumunu kaydeder. Örnek: `.gameplay.save/slot1`
- `.gameplay.set.flag/key/value`: Oyun hafızasında bir mantıksal bayrak ayarlar. Örnek: `.gameplay.set.flag/boss_yenildi/1`
- `.gameplay.set.hp/value`: Mevcut canı doğrudan belirtilen değere eşitler. Örnek: `.gameplay.set.hp/100`
- `.gameplay.set.max_hp/value`: Maksimum can sınırını belirler. Örnek: `.gameplay.set.max_hp/250` Aynısı: `.gameplay.set.max.hp`
- `.gameplay.set.time[/time_str]`: Oyun dünyasının saatini ayarlar. Örnek: `.gameplay.set.time`
- `.gameplay.take.damage/amount`: Hasar uygular, kalkan/zırhtan otomatik düşer. Örnek: `.gameplay.take.damage/20`
- `.gameplay.teleport/x/y[/z]`: Karakteri anında (X, Y) koordinatına ışınlar. Örnek: `.gameplay.teleport/450/300`
- `.gameplay.use.item/item_id`: Envanterdeki eşyayı kullanır ve etkisini tetikler. Örnek: `.gameplay.use.item/saglik_iksiri`

### goto

- `.goto/target_label`: Verilen etikete atlar. Örnek: `.goto/son`

### hardware

- `.hardware.desktop.widget[/transparency]`: Oyunu masaüstünde serbest gezen karaktere çevirir. Örnek: `.hardware.desktop.widget`
- `.hardware.mic.listen[/sensitivity][/action_or_label]`: Mikrofonu dinler; oyuncu çığlık atarsa etikete zıplar!. Örnek: `.hardware.mic.listen/75/:ciglik_oldu`

### if

- `.if.eq/var_or_val1/var_or_val2/target_label`: İki değer eşitse etikete atlar. Örnek: `.if.eq/sonuc/sonuc/son`
- `.if.gt/var_or_val1/var_or_val2/target_label`: Birinci değer büyükse etikete atlar. Örnek: `.if.gt/sonuc/sonuc/son`
- `.if.gte/var_or_val1/var_or_val2/target_label`: Birinci değer büyük veya eşitse etikete atlar. Örnek: `.if.gte/sonuc/sonuc/son`
- `.if.lt/var_or_val1/var_or_val2/target_label`: Birinci değer küçükse etikete atlar. Örnek: `.if.lt/sonuc/sonuc/son`
- `.if.lte/var_or_val1/var_or_val2/target_label`: Birinci değer küçük veya eşitse etikete atlar. Örnek: `.if.lte/sonuc/sonuc/son`
- `.if.neq/var_or_val1/var_or_val2/target_label`: İki değer farklıysa etikete atlar. Örnek: `.if.neq/sonuc/sonuc/son`

### image

- `.image.add.assets/name/x/y[/z]`: Kayıtlı görseli dünyada bir konuma yerleştirir. Örnek: `.image.add.assets/kahraman/10/20`
- `.image.draw.bar/x/y/width/current/maximum[/color][/label]`: Can/mana ilerleme çubuğu çizer. Örnek: `.image.draw.bar/2/1/75/100/20/green/red`
- `.image.draw.box/x/y/w/h[/title][/fg]`: Çerçeveli arayüz kutusu çizer. Örnek: `.image.draw.box/10/5/30/10/ /cyan`
- `.image.draw.text/x/y/text[/fg]`: Ekrana renkli metin yazar. Örnek: `.image.draw.text/5/2/SKOR: 1500/yellow`
- `.image.play.anim/sprite_name/anim_name`: Koordinatta sprite animasyonu oynatır. Örnek: `.image.play.anim/hero/idle`
- `.image.set.opacity/asset_name[/opacity]`: Görselin şeffaflığını ayarlar (0.0 - 1.0). Örnek: `.image.set.opacity/hero`
- `.image.set.scale/asset_name[/scale]`: Görselin ölçeğini çarpar. Örnek: `.image.set.scale/logo/1.5`

### input

- `.input.answer/a_id/q_id/answer[/target_label]`: Soru kartına bir yanıt seçeneği ekler. Örnek: `.input.answer/c1/kapi/Demir Kapi/:demir_rotasi`
- `.input.bind.gamepad/button_name/action`: Gamepad tuşunu etikete bağlar. Örnek: `.input.bind.gamepad/A/:zipla`
- `.input.bind.key/key/action`: Klavyede bir tuşa basıldığında etikete atlar. Örnek: `.input.bind.key/SPACE/:zipla`
- `.input.bind.mouse/mouse_button/command_target`: Fare butonunu etikete bağlar. Örnek: `.input.bind.mouse/left/:ates_et`
- `.input.clear.keys`: Tüm tuş bağlamalarını sıfırlar. Örnek: `.input.clear.keys`
- `.input.question/q_id/text`: Ekrana seçimli soru kartı çıkarır. Örnek: `.input.question/kapi/Hangi kapiyi sececeksin?`

### io

- `.io.print[/text][/color]`: Ekrana renkli metin yazdırır. Örnek: `.io.print` Aynısı: `.console.log`, `.system.print`

### label

- `.label/label_name`: Atlama etiketi tanımlar. Örnek: `.label/son`

### light2d

- `.light2d.ambient[/color][/alpha]`: Ortam karanlık sisini ayarlar (0.0 - 1.0). Örnek: `.light2d.ambient/#090d16/0.82`
- `.light2d.clear`: Tüm dinamik ışıkları sıfırlar. Örnek: `.light2d.clear`
- `.light2d.point/x/y[/radius][/color][/intensity][/flicker]`: Karanlığı aydınlatan radyal noktasal meşale ışığı açar. Örnek: `.light2d.point/400/300/220/#ffd27f/1.0/true`

### math

- `.math.add/var_name/amount`: Değişkene sayı ekler. Örnek: `.math.add/sayac/10`
- `.math.calc/target_var/expression`: İfadeyi hesaplayıp değişkene yazar. Örnek: `.math.calc/sonuc/2+3`
- `.math.sub/var_name/amount`: Değişkenden sayı çıkarır. Örnek: `.math.sub/sayac/10`

### mobile

- `.mobile.controls.enable[/enabled]`: Sanal mobil kontrolleri gösterir/gizler. Örnek: `.mobile.controls.enable/true` Aynısı: `.mobile.touch.enable`
- `.mobile.controls.layout[/mode]`: Kontrol şablonunu seçer. Örnek: `.mobile.controls.layout/dpad_actions`
- `.mobile.controls.opacity[/opacity]`: Sanal butonların şeffaflığını ayarlar. Örnek: `.mobile.controls.opacity/0.75`
- `.mobile.orientation[/orientation]`: Ekran yönünü kilitler. Örnek: `.mobile.orientation/landscape`
- `.mobile.touch.simulate[/x][/y][/action][/pointer_id]`: Dokunmatik ekran girdisini simüle eder. Örnek: `.mobile.touch.simulate/150/400/down`
- `.mobile.vibrate[/duration_ms]`: Mobil haptik titreşim motorunu çalıştırır. Örnek: `.mobile.vibrate/50` Aynısı: `.mobile.haptic`

### model

- `.model.anim.count/instance_id[/target_var]`: Modelin animasyon sayısını değişkene yazar. Örnek: `.model.anim.count/hero`
- `.model.anim.scan/instance_id[/dir_parts...]`: Klasörde modelin animasyonlarını tarar. Örnek: `.model.anim.scan/hero/1/2`
- `.model.anim.stop/instance_id`: Oynatılan animasyonu durdurur. Örnek: `.model.anim.stop/hero` Aynısı: `.anim.model.stop`, `.3d.model.anim.stop`, `.surascript.3d.model.anim.stop`
- `.model.destroy/instance_id`: Modeli sahneden ve bellekten siler. Örnek: `.model.destroy/hero` Aynısı: `.model.delete`, `.model.remove`, `.3d.model.destroy`
- `.model.import/template_id[/path_parts...]`: Modeli belleğe önbellekler. Örnek: `.model.import/hero/"assets/hero.obj"` Aynısı: `.model.load`, `.3d.model.import`
- `.model.info/instance_id[/target_var]`: Model bilgisini değişkene yazar. Örnek: `.model.info/hero` Aynısı: `.3d.model.info`
- `.model.move/instance_id/dx/dy[/dz]`: Modeli dx, dy, dz kadar taşır. Örnek: `.model.move/hero/1/0` Aynısı: `.3d.model.move`, `.surascript.3d.model.move`
- `.model.position/instance_id/x/y/z`: Modelin konumunu günceller. Örnek: `.model.position/hero/15/2/-5` Aynısı: `.model.pos`, `.3d.model.pos`
- `.model.rotate/instance_id/yaw[/pitch][/roll]`: Modeli döndürür. Örnek: `.model.rotate/hero/2` Aynısı: `.3d.model.rotate`, `.surascript.3d.model.rotate`
- `.model.scale/instance_id/sx[/sy][/sz]`: Modelin X, Y, Z boyutlarını çarpar. Örnek: `.model.scale/hero/1.2/1.2/1.2` Aynısı: `.3d.model.scale`, `.surascript.3d.model.scale`
- `.model.scan.all/instance_id[/dir_parts...]`: Modelin animasyon ve dokularını klasörde tarar. Örnek: `.model.scan.all/hero/1/2`
- `.model.set.color/instance_id/r_or_col[/g][/b]`: Modelin albedo temel rengini ayarlar. Örnek: `.model.set.color/hero/#e74c3c` Aynısı: `.model.color`, `.3d.model.color`
- `.model.set.material/instance_id[/metallic][/roughness][/emission]`: Modele tanımlı PBR materyali atar. Örnek: `.model.set.material/hero/krom_metal` Aynısı: `.model.material`
- `.model.spawn/instance_id[/args...]`: Önbellekteki modeli sahnede üretir. Örnek: `.model.spawn/hero/0/0/0` Aynısı: `.model.create`, `.3d.model.spawn`
- `.model.texture.count/instance_id[/target_var]`: Modelin doku sayısını değişkene yazar. Örnek: `.model.texture.count/hero`
- `.model.texture.get/instance_id/slot_or_name[/target_var]`: Modelin bir dokusunun yolunu değişkene yazar. Örnek: `.model.texture.get/hero/2`
- `.model.texture.list/instance_id[/target_var]`: Modelin dokularını listeleyip değişkene yazar. Örnek: `.model.texture.list/hero`
- `.model.texture.scan/instance_id[/dir_parts...]`: Klasörde modelin dokularını tarar. Örnek: `.model.texture.scan/hero/1/2`
- `.model.texture.set/instance_id/slot_or_name[/path_parts...]`: Modelin doku (texture) haritasını değiştirir. Örnek: `.model.texture.set/hero/"assets/hero_gold.png"`

### move

- `.move.dash`: Aniden belirtilen yöne ileri atılır (Dash). Örnek: `.move.dash`
- `.move.grapple[/tx][/ty][/tz]`: Kanca atarak belirtilen noktaya hızla çeker. Örnek: `.move.grapple/150/80/25.0`
- `.move.slide`: Karakterin kayma (Slide) mekaniğini başlatır. Örnek: `.move.slide`
- `.move.wall.jump`: Duvardan sıçrama yaptırır. Örnek: `.move.wall.jump`

### music

- `.music.beep[/freq][/duration_ms]`: Donanımsal retro bip sesi üretir. Örnek: `.music.beep/440/200`
- `.music.fade.bgm[/direction][/duration]`: Müziği yavaşça kısar/açar (Fade). Örnek: `.music.fade.bgm/0/3.0` Aynısı: `.audio.fade.bgm`
- `.music.play.bgm/bgm_name`: Arka plan müziği başlatır. Örnek: `.music.play.bgm/orman` Aynısı: `.audio.play.bgm`
- `.music.play.sfx/sfx_name`: Anlık ses efekti çalar. Örnek: `.music.play.sfx/2` Aynısı: `.audio.play.sfx`
- `.music.set.volume/volume`: Genel müzik ses düzeyini ayarlar. Örnek: `.music.set.volume/70` Aynısı: `.audio.set.volume`
- `.music.stop.bgm`: Çalan arka plan müziğini durdurur. Örnek: `.music.stop.bgm` Aynısı: `.audio.stop.bgm`

### needs

- `.needs.check_penalty/player_id/need_type[/target_label]`: İhtiyaç kritik seviyeye inince etikete zıplar. Örnek: `.needs.check_penalty/hunger/:bayilma`
- `.needs.drain_rate/room_type/need_type/multiplier`: Oda türüne göre bir ihtiyacın azalma hızını ayarlar. Örnek: `.needs.drain_rate/mutfak/aclik/2`
- `.needs.get/player_id/need_type/target_var`: Oyuncunun bir ihtiyaç değerini değişkene yazar. Örnek: `.needs.get/oyuncu1/aclik/sonuc`
- `.needs.info/player_id`: Oyuncunun ihtiyaç durumunu gösterir. Örnek: `.needs.info/oyuncu1`
- `.needs.set/player_id/need_type/value`: Açlık/susuzluk ihtiyacını ayarlar. Örnek: `.needs.set/oyuncu1/aclik/10`

### network

- `.network.authority.transfer/object_id/new_owner_id`: Ağ nesnesinin sahipliğini başka oyuncuya verir. Örnek: `.network.authority.transfer/object1/new_owner1`
- `.network.host[/port]`: Çok oyunculu sunucu başlatır. Örnek: `.network.host/7777`
- `.network.join[/ip][/port]`: Belirtilen sunucuya katılır. Örnek: `.network.join/127.0.0.1/7777`
- `.network.lobby.create[/lobby_name][/max_players][/port]`: Çok oyunculu bekleme odası oluşturur. Örnek: `.network.lobby.create/Arena/8/7777`
- `.network.lobby.set_slot/player_id/chosen_room_type`: Lobide oyuncunun oda türünü seçer. Örnek: `.network.lobby.set_slot/oyuncu1/mutfak`
- `.network.lobby.start_draft[/duration_sec]`: Karakter/harita seçim aşamasını başlatır. Örnek: `.network.lobby.start_draft/30`
- `.network.packet.build/target_var`: Oyuncu verisinden ağ paketi hazırlar. Örnek: `.network.packet.build/sonuc` Aynısı: `.networkdata.packet.build`, `.surascript.networkdata.packet.build`
- `.network.project/server_ip[/port]`: Sunucu adresi ve portunu ayarlar. Örnek: `.network.project/127.0.0.1` Aynısı: `.networkdata.project`, `.surascript.networkdata.project`
- `.network.rpc.broadcast/cmd_name[/params...]`: Tüm bağlı oyunculara RPC yollar. Örnek: `.network.rpc.broadcast/duyuru/Basladi`
- `.network.rpc.send/target_client_id/cmd_name[/params...]`: Belirli bir oyuncuya uzaktan RPC çağrısı atar. Örnek: `.network.rpc.send/p2/hasar_al/25`
- `.network.sync/object_name`: Nesneyi ağ eşitlemesine ekler. Örnek: `.network.sync/kutu1`
- `.network.sync.transform/object_id[/update_hz][/x][/y][/z]`: Pozisyon ve rotasyonu ağa senkronize eder. Örnek: `.network.sync.transform/player/20`
- `.network.voice.create_channel/room_id`: Oda için sesli kanal açar. Örnek: `.network.voice.create_channel/oda1`
- `.network.voice.sabotage/raider_id/channel_id`: Sesli kanalı sabote eder. Örnek: `.network.voice.sabotage/raider1/channel1`

### news

- `.news.broadcast/author_id[/text_parts...]`: Haber yayınlar. Örnek: `.news.broadcast/author1/1/2`
- `.news.filter.profanity[/enabled]`: Haberlerde küfür filtresini açar/kapatır. Örnek: `.news.filter.profanity`

### npc

- `.npc.appearance.export_vroid/npc_id[/file_path]`: NPC görünümünü VRoid JSON dosyasına yazar. Örnek: `.npc.appearance.export_vroid/koylu1`
- `.npc.appearance.randomize/npc_id[/gender]`: NPC görünümünü rastgele oluşturur. Örnek: `.npc.appearance.randomize/koylu1`
- `.npc.appearance.set_hair/npc_id[/preset][/color]`: NPC saç biçimi ve rengini ayarlar. Örnek: `.npc.appearance.set_hair/koylu1`
- `.npc.appearance.set_outfit/npc_id[/outfit][/color]`: NPC kıyafeti ve rengini ayarlar. Örnek: `.npc.appearance.set_outfit/koylu1`
- `.npc.behavior.assign/npc_id[/template]`: NPC'ye hazır davranış şablonu atar. Örnek: `.npc.behavior.assign/koylu1`
- `.npc.blackboard.get/npc_id/key`: NPC hafızasından bir değer okur. Örnek: `.npc.blackboard.get/koylu1/w`
- `.npc.blackboard.set/npc_id/key/value[/ttl]`: NPC hafızasına değer yazar. Örnek: `.npc.blackboard.set/koylu1/w/10`
- `.npc.create[/npc_id][/name][/template]`: Yeni NPC oluşturur. Örnek: `.npc.create`
- `.npc.group.add_member/group_id/npc_id[/is_leader]`: NPC'yi gruba ekler. Örnek: `.npc.group.add_member/group1/koylu1`
- `.npc.group.broadcast_threat/group_id/x/y/z`: Gruba tehdit konumunu bildirir. Örnek: `.npc.group.broadcast_threat/group1/10/20/5`
- `.npc.group.create/group_id[/formation][/spacing]`: NPC grubu oluşturur. Örnek: `.npc.group.create/group1`
- `.npc.move.to/npc_id/x/y/z`: NPC'yi verilen konuma yürütür. Örnek: `.npc.move.to/koylu1/10/20/5`
- `.npc.patrol.add_waypoint/npc_id/x/y/z`: NPC devriye yoluna nokta ekler. Örnek: `.npc.patrol.add_waypoint/koylu1/10/20/5`
- `.npc.perception.set/npc_id[/v_range][/v_fov][/hearing]`: NPC görme mesafesi, görüş açısı ve duymasını ayarlar. Örnek: `.npc.perception.set/koylu1`
- `.npc.personality.set/npc_id/trait/value`: NPC kişilik özelliğini ayarlar. Örnek: `.npc.personality.set/koylu1/trait/10`
- `.npc.studio.open`: NPC stüdyosu penceresini açar. Örnek: `.npc.studio.open` (pencere/döngü açar, burada denenmedi)

### os

- `.os.get.sysinfo/metric/target_var`: Sistem bilgisi alanını değişkene yazar. Örnek: `.os.get.sysinfo/os/sonuc`
- `.os.run.cmd/command_line`: Güvenlik denetiminden geçen sistem komutu çalıştırır. Örnek: `.os.run.cmd/echo merhaba`

### particle

- `.particle.burst[/args...]`: Parçacık patlaması yapar. Örnek: `.particle.burst/1/2`
- `.particle.clear`: Tüm parçacıkları temizler. Örnek: `.particle.clear`
- `.particle.create.emitter/emitter_id[/args...]`: Parçacık yayıcı oluşturur. Örnek: `.particle.create.emitter/emitter1/1/2`
- `.particle.custom/x/y[/count][/speed_min][/speed_max][/color][/end_color]`: Özel ayarlı parçacık üretir. Örnek: `.particle.custom/10/20`
- `.particle.draw`: Canlı partikülleri sahneye çizer. Örnek: `.particle.draw`
- `.particle.emit/preset/x/y[/count]`: Hazır partikül patlatır (`fire`, `smoke`, `explosion`, `sparks`, `blood`, `magic`, `rain`, `snow`). Örnek: `.particle.emit/explosion/400/300/35` Aynısı: `.particle2d.emit`, `.particles2d.emit`
- `.particle.set.style/emitter_id/style_name`: Parçacık yayıcının stilini değiştirir. Örnek: `.particle.set.style/emitter1/ates`
- `.particle.update[/dt]`: Tüm partiküllerin hız, yerçekimi ve ömrünü günceller. Örnek: `.particle.update`

### physics

- `.physics.clear_state[/room_id]`: Kayıtlı fizik durumunu siler. Örnek: `.physics.clear_state` Aynısı: `.data.clear_physics_state`, `.surascript.data.clear_physics_state`
- `.physics.enable.collision/obj1/obj2`: İki grup arasında katı çarpışmayı açar. Örnek: `.physics.enable.collision/player/duvarlar`
- `.physics.hitbox.box/obj_id/w/h`: Nesneye dikdörtgen (AABB) çarpışma kutusu atar. Örnek: `.physics.hitbox.box/player/32/64`
- `.physics.hitbox.circle/obj_id/radius`: Nesneye dairesel (Radius) çarpışma alanı atar. Örnek: `.physics.hitbox.circle/ates_topu/16`
- `.physics.on.hit/obj1/obj2/target_label`: İki nesne çarpışınca etikete atlar. Örnek: `.physics.on.hit/obj1/obj2/son`
- `.physics.push/object_id/fx/fy[/force]`: Nesneye anlık darbe itme kuvveti uygular. Örnek: `.physics.push/dusman/-1/0/75.0`
- `.physics.ragdoll/object_id`: Karakter öldüğünde kemik fiziğini serbest bırakır. Örnek: `.physics.ragdoll/dusman_1`
- `.physics.save_state[/room_id]`: Odanın fizik durumunu kaydeder. Örnek: `.physics.save_state` Aynısı: `.data.save_physics_state`, `.surascript.data.save_physics_state`
- `.physics.set.gravity[/x][/y][/z]`: Dünyanın yerçekimini ayarlar (9.8 standart). Örnek: `.physics.set.gravity/9.8`
- `.physics.set.jump.force[/force]`: Zıplama kuvvetini ayarlar. Örnek: `.physics.set.jump.force`
- `.physics.set.mass/object_id[/mass]`: Nesnenin kütlesini ayarlar. Örnek: `.physics.set.mass/sandik/150`
- `.physics.world[/gx][/gy][/gz]`: Dünyanın yerçekimi vektörünü ayarlar. Örnek: `.physics.world` Aynısı: `.physicsdata.world`, `.data.physics.world`, `.surascript.physicsdata.world`

### procgen

- `.procgen.dungeon.bsp[/map_name][/width][/height][/min_room_size]`: BSP algoritmasıyla rastgele zindan üretir. Örnek: `.procgen.dungeon.bsp/80/40/12/12345`

### puzzle

- `.puzzle.lever.create/lever_id/x/y/target_door_id`: Bir kapıya bağlı kol (lever) oluşturur. Örnek: `.puzzle.lever.create/lever1/10/20/target_door1`
- `.puzzle.lever.toggle/lever_id`: Kolun durumunu değiştirir. Örnek: `.puzzle.lever.toggle/lever1`

### quest

- `.quest.complete/q_id`: Görevi tamamlar ve ödülleri dağıtır. Örnek: `.quest.complete/kurt_avi` Aynısı: `.gameplay.complete.quest`
- `.quest.start/q_id[/title][/target]`: Görevi aktif görevler listesine alır. Örnek: `.quest.start/kurt_avi` Aynısı: `.gameplay.start.quest`

### room

- `.room.claim/player_id/room_name`: Zindan odasının sahipliğini belirler. Örnek: `.room.claim/oda_1/player`
- `.room.set_heat/room_name/heat_level`: Odanın sıcaklık değerini ayarlar. Örnek: `.room.set_heat/mutfak/2`
- `.room.spin_bottle/player_list[/target_var]`: Şişe çevirip listeden bir oyuncu seçer. Örnek: `.room.spin_bottle/2`

### sart

- `.sart.bind/entity_id/tree_or_path`: NPC/düşmana davranış ağacını bağlar. Örnek: `.sart.bind/npc_1/muhafiz`
- `.sart.compile/src_path[/dst_path]`: `.sart` dosyasını çalışma zamanı `.sartc.json` biçimine derler. Örnek: `.sart.compile/kayit.json` (önce kayıtlı dosya gerekir)
- `.sart.emit_event/event_name`: SART olay kancasını tetikler. Örnek: `.sart.emit_event/player_spotted`
- `.sart.load/sart_path[/alias]`: `.sart` belgesini yükler ve derlenmiş ağacı önbelleğe alır. Örnek: `.sart.load/kayit.json` (önce kayıtlı dosya gerekir)

### sprite

- `.sprite.anchor/sprite_id[/anchor]`: Sprite'ın tutunma noktasını ayarlar. Örnek: `.sprite.anchor/sprite1`
- `.sprite.anim/sheet_id/anim_name/frames_str[/fps][/loop]`: Animasyon dizilimi kaydeder. Örnek: `.sprite.anim/hero_sheet/kos/0,1,2,3/12/true` Aynısı: `.sprite2d.anim`
- `.sprite.create/sprite_id/width/height[/color]`: Düz renkli dikdörtgen sprite üretir. Örnek: `.sprite.create/kutu/32/32/#ffe600` Aynısı: `.sprite2d.create`
- `.sprite.draw/sprite_id/x/y[/scale][/rot][/alpha][/flip_x][/flip_y]`: Ekran koordinatında (UI) sprite çizer. Örnek: `.sprite.draw/logo/100/50/1.0/0/1.0` Aynısı: `.sprite2d.draw`
- `.sprite.draw_world/sprite_id/x/y[/scale][/rot][/alpha][/flip_x][/flip_y]`: Kamera projeksiyonuyla dünya koordinatında çizer. Örnek: `.sprite.draw_world/kahraman/400/300/1.0/0/1.0` Aynısı: `.sprite2d.draw_world`
- `.sprite.load/sprite_id/file_path`: PNG/JPG görsel dosyasını sprite olarak yükler. Örnek: `.sprite.load/sprite1/kayit.json` Aynısı: `.sprite2d.load`
- `.sprite.sheet/sheet_id/file_path/frame_w/frame_h[/spacing][/margin]`: Spritesheet görselini karelere dilimler. Örnek: `.sprite.sheet/hero_sheet/"assets/hero.png"/32/32` Aynısı: `.sprite2d.sheet`
- `.sprite.tint/sprite_id/color`: Sprite'a renk tonu verir. Örnek: `.sprite.tint/sprite1/#00e5ff`

### super

- `.super.env.set_weather[/weather][/hour]`: Dinamik atmosfer + gün ışığı saatini SuraGL ile eşitler. Örnek: `.super.env.set_weather/rain/14.5`
- `.super.perf.report[/target_var]`: FPS ve kare süresi özetini değişkene yazar. Örnek: `.super.perf.report/perf_rapor`
- `.super.vehicle.spawn[/vehicle_id][/x][/y][/z]`: Fizik tabanlı araç nesnesi doğurur. Örnek: `.super.vehicle.spawn/car1/0/0/0`
- `.super.world.set_origin/lat/lon[/alt_m]`: Metrik UTM/GeoOrigin dünya çapası kurar. Örnek: `.super.world.set_origin/40.2159/28.3590/38.0`

### suragl

- `.suragl.add.light/l_id/x/y/z[/r][/g][/b][/intensity][/radius]`: Dinamik noktasal ışık kaynağı ekler. Örnek: `.suragl.add.light/mesale/10/3/5/1.0/0.6/0.2/4.0/15.0`
- `.suragl.fluid.blood_pool/x/y[/z][/spread_rate][/dry_time]`: Fiziksel olarak yayılan sıvı/kan gölü oluşturur. Örnek: `.suragl.fluid.blood_pool/5/0/2/1.2/45.0`
- `.suragl.gi.enable[/bounces][/quality]`: Dolaylı küresel aydınlatma (Global Illumination). Örnek: `.suragl.gi.enable/2/high`
- `.suragl.init[/width][/height][/title]`: Donanım hızlandırmalı 3D pencereyi başlatır. Örnek: `.suragl.init/1920/1080/SuraGL 3D` Aynısı: `.surascript.3d.init`
- `.suragl.light.set.color/l_id[/r][/g][/b]`: Mevcut ışığın RGB rengini günceller. Örnek: `.suragl.light.set.color/mesale/0.2/0.8/1.0` Aynısı: `.suragl.add.light.set.color`
- `.suragl.material.emission/object_name[/color_hex][/intensity]`: Parlayan neon (emissive) ışık atar. Örnek: `.suragl.material.emission/neon_tabela/#00e5ff/5.0`
- `.suragl.material.pbr/object_name[/args...]`: Gerçekçi PBR materyali tanımlar. Örnek: `.suragl.material.pbr/kutu1/1/2` Aynısı: `.3d.material.pbr`, `.surascript.3d.material.pbr`
- `.suragl.material.tessellation/object_name[/depth_amount]`: Yüzeyi donanımsal mozaiklemeyle detaylandırır. Örnek: `.suragl.material.tessellation/zemin/4`
- `.suragl.post.depth_of_field[/focal_distance][/blur_amount][/focus_speed]`: Sinematik alan derinliği (Bokeh) uygular. Örnek: `.suragl.post.depth_of_field/15.0/0.8`
- `.suragl.post.lens_flare[/light_source][/flare_type][/intensity]`: Lense doğrudan ışık vurduğundaki parlamayı yönetir. Örnek: `.suragl.post.lens_flare/1.0`
- `.suragl.post.vhs_glitch[/intensity][/rgb_shift][/scratches]`: 90'lar VHS kaset bozulması efekti uygular. Örnek: `.suragl.post.vhs_glitch/0.4/1.2`
- `.suragl.render.frame`: SuraGL ile tek kare çizer. Örnek: `.suragl.render.frame`
- `.suragl.run.loop`: SuraGL ana döngüsünü başlatır (parametre almaz). Örnek: `.suragl.run.loop` (pencere/döngü açar, burada denenmedi) Aynısı: `.surascript.3d.run`
- `.suragl.set.bloom[/enabled]`: Parlak alanlarda ışık yayılması (Glow) açar. Örnek: `.suragl.set.bloom`
- `.suragl.set.camera/x/y/z[/pitch][/yaw]`: 3D kamera konumu ve açısını ayarlar. Örnek: `.suragl.set.camera/10/20/5`
- `.suragl.set.fog[/color][/density]`: Atmosferik derinlik sisi uygular. Örnek: `.suragl.set.fog`
- `.suragl.set.godrays[/enabled]`: Güneş ışık huzmeleri (Crepuscular rays) açar. Örnek: `.suragl.set.godrays`
- `.suragl.set.lut/theme`: Renk derecelendirme profili uygular. Örnek: `.suragl.set.lut/cinematic_teal_orange`
- `.suragl.set.post[/bloom][/godrays][/ssao][/ascii_hybrid]`: Bloom, ışık huzmesi, SSAO ve ASCII efektlerini ayarlar. Örnek: `.suragl.set.post`
- `.suragl.set.quality[/preset]`: Tüm grafik ayarlarını tek tıkla optimize eder. Örnek: `.suragl.set.quality/high`
- `.suragl.set.render_scale[/scale]`: Dahili ekran ölçeğini ayarlar (Upscale/Downscale). Örnek: `.suragl.set.render_scale/1.0`
- `.suragl.set.scene_mode[/mode]`: Sahne render profilini değiştirir. Örnek: `.suragl.set.scene_mode/pbr` Aynısı: `.suragl.scene.mode`, `.3d.scene_mode`, `.surascript.3d.scene_mode`
- `.suragl.set.skybox[/theme]`: Arka plan gökyüzü küresini ayarlar. Örnek: `.suragl.set.skybox/sunset` Aynısı: `.3d.skybox`, `.suragl.skybox`, `.surascript.3d.skybox`
- `.suragl.set.ssao[/enabled]`: Ortam örtmesiyle köşe gölgeleri ekler. Örnek: `.suragl.set.ssao`
- `.suragl.shader.ascii_mode[/active][/charset][/palette]`: Tüm sahneyi gerçek zamanlı dinamik ASCII yapar. Örnek: `.suragl.shader.ascii_mode/@%#*+=-:. /12`
- `.suragl.shader.inject/shader_name/target_object/glsl_source_or_path`: Render hattına doğrudan GLSL gölgelendirici ekler. Örnek: `.suragl.shader.inject/2/kutu1/kayit.json`
- `.suragl.shadow.softness/light_name[/softness_radius]`: PCSS yumuşak gölge filtresini ayarlar. Örnek: `.suragl.shadow.softness/2.5`
- `.suragl.ssr.enable[/quality][/sharpness]`: Islak yüzeylerde gerçek zamanlı ekran yansıması. Örnek: `.suragl.ssr.enable/64/50.0`
- `.suragl.volumetric.fog[/color][/density][/interactive]`: 3D hacimsel ışık kıran sis simülasyonu. Örnek: `.suragl.volumetric.fog/0.5/0.8/12.0`
- `.suragl.volumetric.light/light_name[/dust_amount][/length]`: Işık kaynağına konik hacimsel demet verir. Örnek: `.suragl.volumetric.light/mesale/1.0/32`
- `.suragl.world.set_terrain/cols/rows[/world_w][/world_d][/water_level][/b64_payload]`: Heykel/şehir özel arazi yüksekliğini SuraGL GPU shader'ına yükler. Örnek: `.suragl.world.set_terrain/10/10` (arazi verisi de ister)

### surascript

- `.surascript.3d.camera.look/object_name`: Kameranın bakış yönünü nesneye kilitler. Örnek: `.surascript.3d.camera.look/oyuncu_modeli`
- `.surascript.3d.camera.pos/x/y/z`: 3D kameranın dünyadaki konumunu ayarlar. Örnek: `.surascript.3d.camera.pos/0/5/-12`
- `.surascript.3d.light.sun[/args...]`: Sahneye yönsel güneş ışığı ekler. Örnek: `.surascript.3d.light.sun/1.0/-1.0/0.5/3.0`
- `.surascript.3d.move/name/forward/strafe[/up]`: 3D nesneyi eksenlerinde yerel hareket ettirir. Örnek: `.surascript.3d.move/kutu1/5/0/0`
- `.surascript.3d.physics.gravity/name[/enabled]`: Nesneye yerçekimi fiziği bağlar. Örnek: `.surascript.3d.physics.gravity/kutu1/true`
- `.surascript.3d.rotate/name/yaw_angle[/pitch_angle]`: 3D nesneyi yatay ve dikey açılarda döndürür. Örnek: `.surascript.3d.rotate/kutu1/45/0`
- `.surascript.3d.spawn.cube/name/x/y/z[/color]`: Renkli 3D küp geometrisi oluşturur. Örnek: `.surascript.3d.spawn.cube/kahraman/10/20/5`
- `.surascript.3d.spawn.model/name[/args...]`: Gerçek .OBJ 3D model dosyasını sahneye yükler. Örnek: `.surascript.3d.spawn.model/ejder/"assets/dragon.obj"/10/0/5/1.0`

### surascriptengine

- `.surascriptengine.clear.screen`: Ekranı temizler. Örnek: `.surascriptengine.clear.screen`
- `.surascriptengine.init.screen[/width][/height]`: Ekranı verilen boyutta başlatır. Örnek: `.surascriptengine.init.screen`
- `.surascriptengine.move.player/dx/dy`: Oyuncuyu dx, dy kadar hareket ettirir. Örnek: `.surascriptengine.move.player/1/0`
- `.surascriptengine.reload.screen`: Ekranı yeniden çizer. Örnek: `.surascriptengine.reload.screen`
- `.surascriptengine.set.camera/x/y[/z]`: Kamera konumunu ayarlar. Örnek: `.surascriptengine.set.camera/10/20`
- `.surascriptengine.spawn.moveable.player2d[/x][/y][/char][/color]`: Hareket edebilen 2D oyuncu oluşturur. Örnek: `.surascriptengine.spawn.moveable.player2d`
- `.surascriptengine.spawn.moveable.player3d[/x][/y][/z]`: Hareket edebilen 3D oyuncu oluşturur. Örnek: `.surascriptengine.spawn.moveable.player3d`
- `.surascriptengine.spawn.particle/effect_name/x/y[/z]`: Dünyada parçacık efekti oluşturur. Örnek: `.surascriptengine.spawn.particle/ates/10/20`
- `.surascriptengine.spawn.tile/x/y/char[/color][/solid]`: Haritaya karo yerleştirir. Örnek: `.surascriptengine.spawn.tile/10/20/2`

### system

- `.system.input[/prompt][/result_var][/default_val]`: Kullanıcıdan konsol girdisi alır ve değişkene yazar. Örnek: `.system.input/"Adınız: "/kullanici` Aynısı: `.io.input`, `.input.prompt`

### tilemap

- `.tilemap.check_collision/tilemap_id/x/y/w/h[/result_var]`: Katı karolarla çarpışma kontrolü yapar. Örnek: `.tilemap.check_collision/dungeon/100/100/32/32/carpti`
- `.tilemap.create/tilemap_id[/cols][/rows][/tile_size]`: Çok katmanlı karo haritası oluşturur. Örnek: `.tilemap.create/dungeon/60/40/32` Aynısı: `.tilemap2d.create`
- `.tilemap.draw/tilemap_id`: Görüş alanında olan karoları (frustum culling) çizer. Örnek: `.tilemap.draw/dungeon` Aynısı: `.tilemap2d.draw`
- `.tilemap.from_ascii/tilemap_id/ascii_str[/tile_size]`: ASCII zindan metnini grafiksel tilemap'e dönüştürür. Örnek: `.tilemap.from_ascii/dungeon/#####\n#...#\n#####/32` Aynısı: `.tilemap2d.from_ascii`
- `.tilemap.set_solid/tilemap_id/tile_id[/is_solid]`: Karo türünü katı (geçilmez) yapar veya kaldırır. Örnek: `.tilemap.set_solid/tilemap1/tile1` Aynısı: `.tilemap2d.set_solid`
- `.tilemap.set_tile/tilemap_id/layer_name/col/row/tile_id`: Karo haritasında bir hücreyi ayarlar. Örnek: `.tilemap.set_tile/tilemap1/2/2/3/tile1` Aynısı: `.tilemap2d.set_tile`

### time

- `.time.ghost.play/record_name`: Kaydedilen hayalet hareketini şeffaf oynatır. Örnek: `.time.ghost.play/rekor_turu`
- `.time.ghost.record/record_name`: Karakter hareketlerini hayalet olarak kaydeder. Örnek: `.time.ghost.record/tur1`
- `.time.rewind[/seconds]`: Durumları geriye sarar (Braid mekaniği). Örnek: `.time.rewind/3.0`
- `.time.scale[/scale]`: Oyunun genel hızını çarpar. Örnek: `.time.scale/0.25` Aynısı: `.timescale`
- `.time.sleep[/ms]`: Betik yürütümünü bekletir. Örnek: `.time.sleep/500` Aynısı: `.sleep`

### ui

- `.ui.dialogue.choice[/args...]`: Oyuncuya seçenekli diyalog sunar. Örnek: `.ui.dialogue.choice/Kabul Et/:gorev/Reddet/:kac`
- `.ui.dialogue.show/npc_name/message`: Karakter portresi ve diyalog kutusu açar. Örnek: `.ui.dialogue.show/Bilge/Karanlik yayiliyor.` Aynısı: `.dialogue.show`
- `.ui.draw.hud`: Can, mermi ve mini harita HUD katmanını çizer. Örnek: `.ui.draw.hud`
- `.ui.shake.screen[/intensity][/duration]`: Tüm kullanıcı arayüzünü sarsar. Örnek: `.ui.shake.screen/10/0.5`
- `.ui.show.dialogue/speaker/message`: Konuşan adı ve mesajla diyalog gösterir. Örnek: `.ui.show.dialogue/2/Merhaba`
- `.ui.show.inventory`: Görsel envanter ızgara arayüzünü açar. Örnek: `.ui.show.inventory`
- `.ui.show.notification/text[/duration]`: Sağ üst köşede bildirim rozeti gösterir. Örnek: `.ui.show.notification/Merhaba`
- `.ui.typewriter.text/x/y/text[/fg][/delay_ms]`: Daktilo efektiyle harf harf ekrana yazar. Örnek: `.ui.typewriter.text/10/20/Merhaba`

### unit

- `.unit.set.behavior/unit_id/behavior_type`: Birimin yapay zeka tutumunu belirler. Örnek: `.unit.set.behavior/okcu_1/defensive`
- `.unit.spawn/unit_id[/owner_id][/room_id][/behavior]`: Müttefik veya düşman strateji birimi üretir. Örnek: `.unit.spawn/okcu/25/15/player`
- `.unit.spawn_timer/room_id[/interval_sec][/count][/owner_id]`: Belirli aralıklarla birim üreten zamanlayıcı kurar. Örnek: `.unit.spawn_timer/oda1`

### var

- `.var.add/var_name[/amount]`: Sayısal değişkenin değerini artırır. Örnek: `.var.add/seviye/1`
- `.var.get/var_name[/default]`: Değişkenin değerini okur ve konsola basar. Örnek: `.var.get/seviye`
- `.var.set/var_name/value`: Değişkene doğrudan değer atar (Alternatif: `$x = 5`). Örnek: `.var.set/seviye/5`

### weapon

- `.weapon.create/weapon_id[/args...]`: Yeni silah tanımlar (hitscan/projectile/melee). Örnek: `.weapon.create/m4/35/150/0.1/hitscan`
- `.weapon.reload/weapon_id[/reload_seconds]`: Silahı yeniden doldurur (Reload). Örnek: `.weapon.reload/m4/2.2`
- `.weapon.scope[/args...]`: Optik dürbün takar veya büyütme oranını ayarlar. Örnek: `.weapon.scope/sniper/4.0` Aynısı: `.fps.weapon.scope`, `.weapon.attach.scope`
- `.weapon.set.ammo/weapon_id/current[/reserve]`: Şarjör ve yedek cephaneyi ayarlar. Örnek: `.weapon.set.ammo/m4/30/120`
- `.weapon.set.type/weapon_id[/b_type]`: Silahın mermi tipini günceller. Örnek: `.weapon.set.type/m4/hitscan`

### weather

- `.weather.set/weather_type[/intensity]`: Dinamik hava durumunu ayarlar. Örnek: `.weather.set/rain` Aynısı: `.data.weather`, `.worlddata.weather`, `.surascript.worlddata.weather`

### web

- `.web.api.get/url/target_var`: REST API'ye GET isteği atıp cevabı değişkene yazar. Örnek: `.web.api.get/url/sonuc`
- `.web.download/url/save_path`: İnternetten dosya/yama indirir. Örnek: `.web.download/url/kayit.json`

### world

- `.world.import.city/city_name[/radius_km][/mode]`: Gerçek şehir haritasını 2D karo veya 3D sahne olarak yükler. Örnek: `.world.import.city/2` (internet ister)
- `.world.load.2d/file_path[/level_idx]`: World Building 2D proje dosyasını sahneye yükler. Örnek: `.world.load.2d/kayit.json` (önce kayıtlı dosya gerekir)
- `.world.load.3d/file_path`: World Building 3D proje dosyasını sahneye yükler. Örnek: `.world.load.3d/kayit.json` (önce kayıtlı dosya gerekir)
- `.world.procgen.island[/map_name][/cols][/rows][/seed]`: Prosedürel ada arazisi oluşturur. Örnek: `.world.procgen.island/777/128`
- `.world.studio.open[/initial_mode]`: Dünya kurma stüdyosunu açar. Örnek: `.world.studio.open` (pencere/döngü açar, burada denenmedi)

## Eski yazım (büyük harfli)

Biçimi: `KATEGORI:KOMUT p1, p2`. Yeni kodda noktalı yazımı kullan.

- `ASSETS:LOAD_MAP` = `.assets.load.map`
- `ASSETS:REGISTER_ANIMATION` = `.assets.register.animation`
- `ASSETS:REGISTER_MAP` = `.assets.register.map`
- `ASSETS:REGISTER_SPRITE` = `.assets.register.sprite`
- `CAMERA2D:FOLLOW` = `.camera2d.follow`
- `CAMERA2D:POS` = `.camera2d.pos`
- `CAMERA2D:SHAKE` = `.camera2d.shake`
- `CAMERA2D:ZOOM` = `.camera2d.zoom`
- `DRAW2D:CIRCLE` = `.draw2d.circle`
- `DRAW2D:LINE` = `.draw2d.line`
- `DRAW2D:RECT` = `.draw2d.rect`
- `DRAW2D:TEXT` = `.draw2d.text`
- `ENEMY:REMOVE` = `.enemy.remove`
- `ENEMY:SPAWN` = `.enemy.spawn`
- `ENEMY:UPDATE_AI` = `.enemy.update.ai`
- `ENGINE2D:CLEAR` = `.engine2d.clear`
- `ENGINE2D:CLEAR_SCREEN` = `.surascriptengine.clear.screen`
- `ENGINE2D:INIT` = `.engine2d.init`
- `ENGINE2D:INIT_SCREEN` = `.surascriptengine.init.screen`
- `ENGINE2D:MOVE_PLAYER` = `.surascriptengine.move.player`
- `ENGINE2D:RENDER` = `.surascriptengine.render`
- `ENGINE2D:SET_CAMERA` = `.surascriptengine.set.camera`
- `ENGINE2D:SPAWN_TILE` = `.surascriptengine.spawn.tile`
- `GAMEPLAY:ADD_COIN` = `.gameplay.add.coin`
- `GAMEPLAY:ADD_GOLD` = `.gameplay.add.coin`
- `GAMEPLAY:ADD_ITEM` = `.gameplay.add.item`
- `GAMEPLAY:ADD_XP` = `.gameplay.add.xp`
- `GAMEPLAY:COMPLETE_QUEST` = `.gameplay.complete.quest`
- `GAMEPLAY:HEAL` = `.gameplay.heal`
- `GAMEPLAY:LOAD_STATE` = `.gameplay.load.save`
- `GAMEPLAY:LOG` = `.gameplay.log`
- `GAMEPLAY:REMOVE_ITEM` = `.gameplay.remove.item`
- `GAMEPLAY:SAVE_STATE` = `.gameplay.save`
- `GAMEPLAY:SET_FLAG` = `.gameplay.set.flag`
- `GAMEPLAY:SET_HP` = `.gameplay.set.hp`
- `GAMEPLAY:SET_MAX_HP` = `.gameplay.set.max.hp`
- `GAMEPLAY:START_QUEST` = `.gameplay.start.quest`
- `GAMEPLAY:TAKE_DAMAGE` = `.gameplay.take.damage`
- `GAMEPLAY:USE_ITEM` = `.gameplay.use.item`
- `IMAGE:DRAW_BAR` = `.image.draw.bar`
- `IMAGE:DRAW_BOX` = `.image.draw.box`
- `IMAGE:DRAW_TEXT` = `.image.draw.text`
- `INPUT:BIND_KEY` = `.input.bind.key`
- `INPUT:CLEAR_KEYS` = `.input.clear.keys`
- `LIGHT2D:AMBIENT` = `.light2d.ambient`
- `LIGHT2D:CLEAR` = `.light2d.clear`
- `LIGHT2D:POINT` = `.light2d.point`
- `MUSIC:BEEP` = `.music.beep`
- `MUSIC:PLAY_BGM` = `.music.play.bgm`
- `MUSIC:PLAY_SFX` = `.music.play.sfx`
- `MUSIC:SET_VOLUME` = `.music.set.volume`
- `MUSIC:STOP_BGM` = `.music.stop.bgm`
- `PARTICLE:CLEAR` = `.particle.clear`
- `PARTICLE:DRAW` = `.particle.draw`
- `PARTICLE:EMIT` = `.particle.emit`
- `PARTICLE:UPDATE` = `.particle.update`
- `SPRITE:ANIM` = `.sprite.anim`
- `SPRITE:CREATE` = `.sprite.create`
- `SPRITE:DRAW` = `.sprite.draw`
- `SPRITE:DRAW_WORLD` = `.sprite.draw_world`
- `SPRITE:LOAD` = `.sprite.load`
- `SPRITE:SHEET` = `.sprite.sheet`
- `SURAGL:ADD_LIGHT` = `.suragl.add.light`
- `SURAGL:INIT` = `.suragl.init`
- `SURAGL:RENDER_FRAME` = `.suragl.render.frame`
- `SURAGL:RUN_LOOP` = `.suragl.run.loop`
- `SURAGL:SET_CAMERA` = `.suragl.set.camera`
- `SURAGL:SET_LUT` = `.suragl.set.lut`
- `SURAGL:SET_POST` = `.suragl.set.post`
- `SURAGL:SET_SKYBOX` = `.suragl.set.skybox`
- `TILEMAP:CREATE` = `.tilemap.create`
- `TILEMAP:DRAW` = `.tilemap.draw`
- `TILEMAP:FROM_ASCII` = `.tilemap.from_ascii`
- `TILEMAP:SET_SOLID` = `.tilemap.set_solid`
- `TILEMAP:SET_TILE` = `.tilemap.set_tile`
- `TIME:SLEEP` = `.time.sleep`
- `UI:DRAW_HUD` = `.ui.draw.hud`
- `UI:SHOW_DIALOGUE` = `.ui.show.dialogue`
- `UI:TYPEWRITER` = `.ui.typewriter.text`
- `UI:TYPEWRITER_TEXT` = `.ui.typewriter.text`
