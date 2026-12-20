"""Bouwt de losse pagina's van de Axon-site uit content/pages.md.

Gebruik:  python build_pages.py
Bij livegang op een eigen domein: zet BASE op het domein en LIVE op True,
draai dit script opnieuw en haal ook de noindex uit index.html.
"""
import html, json, re, datetime, pathlib

ROOT = pathlib.Path(__file__).parent
BASE = "https://snefhew.github.io/axon"   # bij livegang: https://axonwebdesign.nl (bijvoorbeeld)
LIVE = False                               # False = noindex + robots Disallow
TODAY = datetime.date.today().isoformat()
GROUPS = ["Voor zzp", "Voor mkb", "Websites", "Hosting", "Vindbaarheid", "Extra's", "Werk", "Branches", "Kennis"]
SECTIONS = {"zzp": "Voor zzp", "mkb": "Voor mkb"}
SHOTS = {"werk/mentink-op-maat": ("werk-mentink-lang.webp", "mentinkopmaat.nl", 4200),
         "werk/le-grand-service": ("werk-legrand-lang.webp", "legrandservice.nl", 5880)}

LOGO = '<svg viewBox="4 4 732 162" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="M506.9 163.1C503.6 162.9 499.4 162.7 498.8 162.5C498.4 162.4 496.9 162.2 495.5 162.0C492.9 161.7 489.7 161.1 487.7 160.5C487.0 160.3 486.0 160.0 485.5 159.9C484.6 159.7 483.1 159.2 480.2 158.2C479.7 158.0 478.9 157.7 478.6 157.5C478.2 157.3 477.4 157.0 476.8 156.7C473.1 155.1 469.4 153.3 468.0 152.4C465.9 151.1 465.0 150.5 463.3 149.2C457.4 144.9 452.5 140.0 448.8 134.6C447.7 132.9 447.0 131.8 447.0 131.7C447.0 131.6 446.9 131.4 446.7 131.1C446.3 130.6 444.5 127.1 444.0 125.9C442.6 122.4 441.4 118.5 441.0 116.2C440.9 115.6 440.7 114.6 440.6 114.1C439.6 110.5 439.4 100.8 440.2 95.8C440.5 93.9 441.2 90.5 441.4 89.6C441.6 89.2 441.9 88.2 442.1 87.5C442.5 85.8 443.4 83.4 443.6 82.9C443.7 82.7 444.2 81.8 444.6 80.8C445.0 79.9 445.5 78.9 445.7 78.6C445.9 78.3 446.3 77.6 446.6 77.2C448.3 74.1 451.4 70.0 454.0 67.1C455.8 65.0 460.5 60.9 463.2 59.0C463.7 58.7 464.2 58.3 464.5 58.1C466.2 56.9 468.9 55.4 473.5 53.1C475.7 52.0 479.9 50.2 480.2 50.2C480.3 50.2 480.9 49.9 481.6 49.7C486.3 47.9 496.6 45.9 504.3 45.3C509.0 45.0 519.6 45.2 521.8 45.7C521.9 45.8 523.1 45.9 524.3 46.1C525.6 46.2 527.1 46.5 527.8 46.6C528.4 46.7 529.7 47.0 530.6 47.2C534.2 47.9 538.1 48.9 540.2 49.7C540.9 50.0 541.6 50.2 541.7 50.2C541.8 50.2 542.3 50.4 542.8 50.6C543.2 50.8 543.6 51.0 543.7 51.0C544.2 51.0 552.3 55.1 555.1 56.7C561.3 60.4 568.4 66.9 572.8 73.2C573.4 74.0 573.8 74.7 573.8 74.8C573.8 74.9 574.0 75.2 574.3 75.6C577.1 79.6 580.0 87.4 581.1 93.8C581.8 97.8 581.8 98.9 581.8 103.7C581.8 108.2 581.8 109.3 581.1 113.7C578.9 127.5 571.6 139.3 559.8 148.2C558.7 149.0 557.5 149.9 557.2 150.1C557.0 150.3 556.4 150.7 556.0 150.9C555.6 151.2 554.8 151.6 554.3 151.9C551.4 153.7 546.1 156.4 543.8 157.2C543.3 157.4 542.3 157.8 541.6 158.0C540.9 158.3 539.9 158.6 539.4 158.8C539.0 158.9 538.2 159.2 537.7 159.4C536.6 159.8 534.3 160.4 531.4 161.0C523.3 162.8 515.9 163.4 506.9 163.1ZM85.2 160.0C84.0 159.5 83.8 158.4 84.6 157.3C84.9 157.0 85.5 156.1 86.0 155.4C86.5 154.7 88.0 152.6 89.4 150.8C90.8 148.9 92.3 146.8 92.8 146.2C94.3 143.9 95.2 142.7 96.1 141.5C96.6 140.8 97.5 139.6 100.4 135.3C100.9 134.5 101.7 133.4 102.2 132.8C103.5 131.1 103.7 130.8 105.7 127.8C106.8 126.2 107.7 124.7 107.9 124.4C108.1 123.8 109.0 123.4 110.3 123.2C110.9 123.1 112.0 122.8 112.8 122.6C113.5 122.4 115.2 121.9 116.5 121.5C117.8 121.2 120.0 120.6 121.2 120.2C122.5 119.8 125.3 119.1 127.5 118.5C129.7 117.9 132.2 117.3 133.2 117.0C134.3 116.7 135.6 116.3 136.3 116.1C137.0 116.0 138.2 115.6 139.0 115.4C139.8 115.2 140.9 114.9 141.6 114.7C142.2 114.6 143.2 114.3 143.8 114.2C145.6 113.8 148.6 113.0 149.6 112.7C153.7 111.4 161.9 109.6 162.2 110.0C162.4 110.3 162.2 110.7 161.7 111.5C161.5 111.8 160.9 112.7 160.4 113.5C158.6 116.1 157.8 117.4 155.8 120.2C154.7 121.8 153.1 124.1 152.2 125.4C151.4 126.7 150.3 128.2 150.0 128.7C149.6 129.2 149.1 129.8 148.9 130.2C148.7 130.5 148.1 131.3 147.6 132.1C147.0 132.8 145.6 134.8 144.4 136.6C143.2 138.3 142.1 139.9 141.9 140.2C141.2 141.2 140.2 142.6 139.8 143.2C139.6 143.5 138.9 144.5 138.2 145.4C137.0 147.0 136.0 148.4 135.0 149.9C134.5 150.6 133.0 152.7 130.9 155.7C130.7 156.0 130.3 156.5 130.1 156.9C129.0 158.5 127.8 159.5 126.4 159.9C125.4 160.2 85.9 160.3 85.2 160.0ZM284.9 159.9C283.0 159.6 282.2 158.9 280.5 156.3C279.9 155.5 279.3 154.7 279.2 154.5C278.9 154.0 276.0 149.6 275.2 148.2C272.0 143.2 272.1 143.4 270.4 140.9C269.1 138.9 268.4 137.9 266.9 135.5C266.5 134.8 264.7 132.2 263.0 129.6C261.3 127.0 259.8 124.6 259.5 124.2C259.3 123.9 259.0 123.4 258.8 123.2C258.6 122.9 258.3 122.5 258.1 122.1C257.9 121.7 257.7 121.2 257.5 121.0C257.3 120.8 256.7 119.8 256.1 118.8C255.5 117.7 254.6 116.4 254.2 115.8C253.1 114.2 253.1 114.1 252.0 112.5C251.5 111.7 250.9 110.7 250.6 110.2C250.3 109.8 249.7 108.9 249.3 108.2C249.0 107.6 248.4 106.7 248.0 106.1C247.7 105.6 246.9 104.3 246.2 103.2C245.5 102.1 244.3 100.3 243.5 99.1C242.8 97.9 242.1 96.8 242.0 96.6C241.9 96.4 241.6 96.0 241.4 95.7C240.7 94.7 241.0 94.0 242.1 94.0C242.4 94.0 243.3 93.9 244.2 93.7C246.3 93.3 254.6 92.1 257.0 91.8C258.0 91.7 259.3 91.5 260.1 91.4C260.8 91.3 262.1 91.1 262.8 91.1C263.6 91.0 265.3 90.8 266.7 90.7C270.8 90.1 273.7 89.8 275.8 89.7C276.8 89.6 278.0 89.5 278.2 89.4C278.8 89.3 279.0 89.4 280.1 91.2C281.1 92.7 281.1 92.7 282.9 95.6C283.5 96.6 284.7 98.4 285.4 99.5C286.2 100.6 287.1 102.1 287.5 102.8C287.9 103.4 288.5 104.4 288.8 104.9C289.2 105.5 290.0 106.9 290.7 108.0C291.9 110.0 293.8 112.9 294.5 113.9C295.2 114.9 296.0 116.1 297.0 117.8C297.6 118.8 298.4 120.1 298.8 120.7C299.2 121.3 299.9 122.5 300.4 123.3C300.9 124.1 301.9 125.7 302.6 126.8C303.3 127.9 304.4 129.6 304.9 130.4C305.4 131.2 306.4 132.7 307.0 133.6C308.3 135.6 308.4 135.8 310.3 138.9C311.2 140.3 312.2 141.8 312.5 142.3C312.8 142.8 313.2 143.5 313.4 143.8C313.8 144.5 314.8 146.0 315.2 146.7C318.0 150.8 317.7 150.8 320.5 147.4C323.7 143.7 324.7 142.5 326.1 141.0C326.9 140.1 328.3 138.5 329.2 137.4C331.3 134.9 334.9 130.8 337.0 128.4C337.9 127.4 339.0 126.1 339.5 125.5C340.0 124.9 340.9 123.8 341.6 123.1C343.8 120.6 346.0 118.1 347.2 116.7C347.9 115.9 348.8 114.8 349.3 114.2C349.8 113.7 351.6 111.7 353.2 109.8C354.8 108.0 356.7 105.8 357.4 105.0C359.5 102.7 360.0 102.0 360.0 101.5C360.0 101.2 359.4 100.4 357.5 98.3C355.2 95.8 348.5 88.2 346.0 85.2C345.4 84.5 343.7 82.5 342.2 80.8C340.7 79.1 338.9 77.2 338.3 76.4C337.6 75.7 336.5 74.4 335.7 73.5C334.9 72.6 333.5 71.1 332.6 70.0C331.7 68.9 330.8 68.0 330.7 67.8C330.5 67.7 329.0 65.9 327.2 63.9C325.4 61.9 323.0 59.1 321.7 57.8C318.1 53.7 317.7 52.9 318.7 51.7L319.3 51.1L334.5 51.0C351.0 51.0 350.4 51.0 352.4 51.9C353.9 52.7 354.9 53.6 357.8 57.0C358.8 58.3 360.4 60.2 361.2 61.2C362.1 62.1 363.5 63.9 364.4 65.0C365.3 66.2 366.5 67.5 367.0 68.1C367.5 68.6 368.3 69.6 368.9 70.2C369.4 70.9 371.1 73.0 372.7 74.9C374.2 76.8 376.0 79.1 376.6 79.9C378.3 82.0 378.2 82.0 380.4 79.4C380.8 78.9 381.6 78.0 382.1 77.5C382.6 76.9 384.3 74.9 385.9 73.0C387.6 71.1 389.8 68.5 390.9 67.2C392.0 66.0 394.4 63.3 396.1 61.2C403.9 52.1 404.6 51.4 407.1 51.0C408.4 50.8 438.2 50.8 438.7 51.0C440.0 51.5 440.1 52.4 439.1 53.6C437.9 55.1 434.8 58.5 433.5 59.9C432.8 60.6 431.4 62.2 430.4 63.3C428.1 66.0 426.1 68.2 424.3 70.1C423.5 70.9 421.5 73.1 419.9 75.0C418.3 76.9 416.3 79.1 415.5 79.9C414.7 80.7 413.5 82.1 412.8 82.8C411.4 84.5 408.5 87.7 408.2 87.9C408.1 88.0 407.4 88.8 406.6 89.7C403.6 93.1 400.5 96.6 399.8 97.5C399.3 98.0 398.5 98.9 397.9 99.6C396.1 101.6 396.1 101.4 398.6 104.1C400.5 106.3 403.3 109.5 404.9 111.5C405.5 112.3 406.6 113.5 407.2 114.2C407.9 115.0 408.8 116.0 409.2 116.5C409.6 116.9 413.6 121.6 418.0 126.7C422.4 131.9 426.9 137.1 427.8 138.2C428.7 139.4 430.2 141.0 431.0 141.9C431.8 142.8 433.3 144.5 434.3 145.7C435.3 146.9 436.7 148.6 437.5 149.5C440.6 153.0 444.4 157.6 444.7 158.1C445.1 158.8 444.9 159.5 444.2 159.9C443.4 160.3 414.5 160.3 411.9 159.9C409.4 159.5 408.2 158.7 406.0 155.9C405.2 154.8 403.2 152.4 401.6 150.5C400.0 148.6 397.7 146.0 396.6 144.6C395.5 143.2 394.3 141.7 393.9 141.2C393.5 140.8 392.1 139.1 390.7 137.5C386.9 133.0 386.7 132.7 385.3 131.0C382.3 127.1 378.2 122.5 377.7 122.5C377.2 122.5 374.2 125.8 371.5 129.2C370.9 130.0 369.9 131.2 369.2 132.0C367.9 133.4 366.7 134.9 363.6 138.7C361.2 141.6 359.1 144.1 357.8 145.5C357.2 146.2 356.1 147.5 355.4 148.4C354.7 149.3 353.1 151.2 351.9 152.5C350.7 153.9 349.1 155.9 348.3 156.9C346.5 159.0 345.5 159.7 343.7 160.0C342.0 160.3 286.3 160.2 284.9 159.9ZM597.2 160.0C596.6 159.8 596.1 159.2 595.8 158.4C595.5 157.2 595.7 51.4 596.0 50.7C596.5 49.7 597.3 49.0 598.3 48.8C599.5 48.6 621.7 48.8 622.8 49.0C623.8 49.3 624.9 50.3 625.3 51.2C625.7 52.0 625.7 52.4 625.8 57.4L625.9 62.8L626.3 62.8C626.7 62.8 627.1 62.5 628.4 61.1C631.3 58.1 632.8 56.9 638.2 53.5C646.2 48.3 659.0 45.0 671.2 45.0C674.2 45.0 679.7 45.4 681.5 45.7C682.0 45.7 683.1 45.9 684.0 46.0C686.9 46.4 693.3 48.0 696.1 49.1C699.8 50.5 700.2 50.7 703.1 52.2C711.1 56.5 715.8 60.7 720.8 67.8C724.5 73.3 727.3 81.6 728.1 89.8C728.2 91.3 728.4 93.3 728.5 94.2C728.6 95.1 728.7 108.6 728.7 127.1C728.7 162.3 728.8 158.8 727.6 159.7C726.9 160.2 700.0 160.4 699.0 159.9C697.7 159.2 697.8 162.1 697.8 128.6C697.7 105.3 697.7 98.4 697.5 97.3C697.4 96.6 697.2 95.2 697.1 94.3C695.9 86.6 692.1 80.4 685.5 75.8C682.8 73.9 680.1 72.7 676.5 71.7C663.2 68.2 648.5 70.2 638.6 76.9C638.1 77.3 637.4 77.8 637.0 78.0C635.8 78.8 632.1 82.7 631.1 84.2C630.3 85.5 629.1 87.6 628.5 89.1C627.9 90.4 627.0 93.8 626.5 97.1L626.1 99.4L626.0 129.0L625.9 158.5L625.3 159.2C624.9 159.6 624.3 159.9 624.0 160.0C623.2 160.2 598.0 160.2 597.2 160.0ZM516.4 138.2C518.3 138.0 520.4 137.7 521.1 137.5C521.8 137.3 522.8 137.1 523.2 137.1C524.5 136.9 530.0 135.0 531.1 134.4C531.4 134.3 531.8 134.1 532.2 133.9C532.7 133.7 533.4 133.3 535.2 132.3C535.7 132.0 536.3 131.5 539.3 129.2C543.1 126.4 547.9 119.8 549.1 115.8C549.2 115.4 549.4 114.8 549.6 114.4C549.7 114.0 550.1 112.5 550.5 110.9C551.5 106.0 551.4 100.4 550.1 95.4C547.4 84.2 537.9 75.1 525.7 71.7C512.3 68.0 495.7 69.8 486.6 75.9C481.2 79.5 479.3 81.4 476.6 85.4C473.9 89.4 472.5 92.5 471.5 97.4C470.9 99.7 470.9 99.8 470.9 104.1L470.9 108.4L471.5 111.0C471.9 112.5 472.3 113.9 472.4 114.1C472.5 114.4 472.7 115.0 472.9 115.4C473.6 118.7 477.5 124.7 480.4 127.4C482.4 129.3 486.7 132.4 488.1 133.0C488.4 133.1 488.8 133.4 489.0 133.5C489.3 133.7 489.7 133.9 490.0 134.0C490.3 134.1 490.8 134.3 491.0 134.5C491.7 135.0 497.1 136.9 498.2 137.1C498.6 137.1 499.4 137.3 500.1 137.5C501.1 137.8 502.9 138.0 507.8 138.4C509.8 138.6 513.5 138.5 516.4 138.2ZM127.2 98.6C127.1 98.4 127.5 97.7 128.9 95.7C129.0 95.5 129.7 94.5 130.4 93.4C131.2 92.3 132.9 89.8 134.3 87.9C135.6 85.9 137.6 83.0 138.7 81.4C141.3 77.7 141.1 77.9 143.2 75.1C144.1 73.7 145.5 71.7 146.3 70.6C148.2 67.8 149.1 66.5 152.3 61.9C154.0 59.6 155.6 57.3 156.0 56.8C156.3 56.2 156.9 55.4 157.2 55.0C157.5 54.6 158.3 53.4 159.0 52.4C159.7 51.4 160.6 50.1 161.1 49.4C161.6 48.8 162.5 47.4 163.2 46.4C167.5 40.2 167.8 39.7 170.1 36.4C171.6 34.2 172.2 33.3 174.1 30.7C174.3 30.3 174.8 29.7 175.1 29.2C175.5 28.7 176.2 27.7 176.7 26.9C177.2 26.2 178.4 24.4 179.4 22.9C181.9 19.3 182.4 18.6 184.0 17.1C187.2 14.0 190.8 11.9 194.7 10.8L196.6 10.3L207.8 10.2C220.4 10.1 222.2 10.3 224.9 11.6C232.1 14.9 232.4 15.3 241.6 29.2C242.4 30.5 243.3 31.8 243.5 32.0C243.6 32.2 244.3 33.2 244.9 34.2C245.5 35.3 246.2 36.3 246.4 36.6C247.2 37.9 248.5 40.0 249.7 41.7C251.2 43.9 255.4 50.5 256.9 52.8C257.2 53.3 258.0 54.5 258.6 55.4C259.2 56.3 260.8 58.8 262.0 60.8C263.3 62.9 264.4 64.8 264.7 65.2C267.3 69.2 268.0 70.3 268.5 71.2C268.9 71.9 269.4 72.7 269.6 73.0C270.1 73.7 270.1 74.3 269.6 74.4C269.4 74.4 265.4 74.5 260.7 74.6C251.7 74.6 247.1 74.8 243.4 75.3C242.2 75.4 239.5 75.7 237.4 75.8C235.3 76.0 233.0 76.2 232.2 76.4C230.6 76.6 230.3 76.5 229.6 75.2C229.3 74.8 228.3 73.3 227.3 71.8C224.5 67.7 224.1 67.1 223.0 65.2C222.4 64.2 220.6 61.4 219.0 59.0C213.2 50.1 212.8 49.5 210.8 46.2C208.5 42.4 208.5 42.4 206.6 45.3C206.2 46.0 205.7 46.8 205.5 47.0C205.3 47.2 205.0 47.7 204.8 48.1C204.6 48.5 204.3 49.0 204.1 49.3C203.0 50.8 200.1 55.0 199.0 56.7C198.3 57.7 197.5 58.8 197.4 59.0C197.2 59.2 196.7 60.0 196.3 60.7C195.5 62.0 194.8 63.0 191.6 67.6C190.6 69.1 188.8 71.8 187.6 73.5C186.4 75.3 185.3 77.0 185.0 77.4C184.3 78.4 181.8 82.1 181.3 83.0C180.6 84.3 180.0 84.6 178.2 84.9C177.3 85.1 175.8 85.4 174.8 85.6C173.9 85.8 172.1 86.2 170.8 86.5C169.6 86.8 167.9 87.2 167.2 87.4C165.4 87.9 163.4 88.4 161.3 88.9C157.3 89.9 150.1 91.8 147.7 92.6C147.0 92.8 145.6 93.2 144.6 93.5C143.6 93.8 142.3 94.2 141.7 94.4C141.1 94.6 140.3 94.9 140.0 94.9C139.7 95.0 139.1 95.2 138.6 95.4C138.1 95.6 137.5 95.8 137.2 95.9C136.8 96.0 136.1 96.2 135.5 96.4C134.9 96.6 133.5 97.1 132.4 97.4C131.3 97.8 129.9 98.2 129.2 98.4C127.7 98.9 127.4 98.9 127.2 98.6Z"/><path fill="#4297e6" d="M9 159C90 108 200 66 323 85 230 84 115 113 9 159Z"/><circle cx="208.5" cy="139" r="21" fill="#4297e6"/></svg>'


def parse(path):
    pages = []
    for chunk in path.read_text(encoding="utf-8").split("=== ")[1:]:
        head, body = chunk.split("\n---\n", 1)
        meta = {"faq": []}
        for line in head.strip().splitlines():
            k, v = line.split(":", 1)
            k, v = k.strip(), v.strip()
            if k == "faq":
                q, a = v.split("||"); meta["faq"].append((q.strip(), a.strip()))
            else:
                meta[k] = v
        meta["related"] = [r.strip() for r in meta.get("related", "").split(",") if r.strip()]
        meta["body"] = body.strip()
        pages.append(meta)
    return pages


def prefix(slug):
    return "../" * (slug.count("/") + 1) if slug else ""


def link(href, pre):
    """Interne links (/slug/ of /) relatief maken, zodat het ook onder /axon/ werkt."""
    if href.startswith("/"):
        return pre + href.lstrip("/") if href != "/" else (pre or "./")
    return href


def inline(t, pre):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    def a(m):
        h = link(m.group(2), pre)
        ext = ' target="_blank" rel="noopener"' if h.startswith("http") else ""
        return f'<a href="{h}"{ext}>{m.group(1)}</a>'
    return re.sub(r"\[(.+?)\]\((.+?)\)", a, t)


def md(src, pre):
    out, lines, i = [], src.splitlines(), 0
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1; continue
        if ln.startswith("## "):
            out.append(f"<h2>{inline(ln[3:], pre)}</h2>"); i += 1
        elif ln.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(f"<li>{inline(lines[i][2:], pre)}</li>"); i += 1
            out.append('<ul class="checks">' + "".join(items) + "</ul>")
        elif re.match(r"\d+\. ", ln):
            items = []
            while i < len(lines) and re.match(r"\d+\. ", lines[i]):
                items.append(f"<li>{inline(re.sub(r'^\d+\. ', '', lines[i]), pre)}</li>"); i += 1
            out.append('<ol class="steps">' + "".join(items) + "</ol>")
        elif ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            cell = lambda c: '<span class="yes" aria-label="ja"></span>' if c == "Ja" else inline(c, pre)
            t = '<div class="table"><table><thead><tr>' + "".join(f"<th>{inline(c, pre)}</th>" for c in rows[0]) + "</tr></thead><tbody>"
            t += "".join("<tr>" + "".join(f"<td>{cell(c)}</td>" for c in r) + "</tr>" for r in rows[2:])
            out.append(t + "</tbody></table></div>")
        elif ln.startswith("> "):
            out.append(f'<p class="callout">{inline(ln[2:], pre)}</p>'); i += 1
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not re.match(r"(## |- |\d+\. |\||> )", lines[i]):
                para.append(lines[i]); i += 1
            out.append(f"<p>{inline(' '.join(para), pre)}</p>")
    return "\n".join(out)


def url(slug):
    return f"{BASE}/{slug}/" if slug else f"{BASE}/"


def head(title, desc, slug, h1, ld, ogtype="website"):
    pre = prefix(slug)
    robots = "index, follow, max-image-preview:large" if LIVE else "noindex, nofollow"
    e = lambda s: html.escape(s, quote=True)
    return f"""<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="{robots}">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url(slug)}">
<meta property="og:type" content="{ogtype}">
<meta property="og:title" content="{e(h1)} | Axon">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url(slug)}">
<meta property="og:image" content="{BASE}/og.jpg">
<meta name="theme-color" content="#0e2140">
<link rel="icon" href="{pre}axon-logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Funnel+Display:wght@400;500;600&family=Funnel+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}pages.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<header class="top">
  <div class="wrap bar">
    <a href="{pre or './'}" class="logo" aria-label="Axon, naar de homepage">{LOGO}</a>
    <nav class="links" aria-label="Navigatie">
      <a href="{pre or './'}">Home</a>
      <a href="{pre}#werk">Werk</a>
      <a href="{pre}#prijzen">Prijzen</a>
      <a href="{pre}meer/">Alle pagina's</a>
      <a href="{pre}#contact" class="cta">Offerte</a>
    </nav>
  </div>
</header>
"""


def foot(pre):
    return f"""<section class="band">
  <div class="wrap band-in">
    <h2>Zin in een site die werkt?</h2>
    <p>Vanaf €199, binnen twee weken online. Je krijgt binnen twee werkdagen een vaste prijs.</p>
    <a class="btn" href="{pre}#contact">Vraag een offerte aan</a>
  </div>
</section>
<footer class="foot">
  <div class="wrap foot-in">
    <a href="{pre or './'}" class="logo" aria-label="Axon, naar de homepage">{LOGO}</a>
    <nav><a href="{pre or './'}">Home</a><a href="{pre}#prijzen">Prijzen</a><a href="{pre}zzp/">Voor zzp</a><a href="{pre}mkb/">Voor mkb</a><a href="{pre}meer/">Alle pagina's</a><a href="{pre}#contact">Contact</a></nav>
    <span>© 2026 Axon</span>
  </div>
</footer>
</body>
</html>
"""


def crumbs(p):
    items = [("Home", "")]
    if p["slug"] != "meer":
        items.append(("Alle pagina's", "meer"))
        top = p["slug"].split("/")[0]
        if "/" in p["slug"] and top in SECTIONS:
            items.append((SECTIONS[top], top))
        items.append((p["h1"], p["slug"]))
    else:
        items.append(("Alle pagina's", "meer"))
    return items


def jsonld(p):
    canon = url(p["slug"])
    graph = [{"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": n + 1, "name": name, "item": url(s)} for n, (name, s) in enumerate(crumbs(p))]}]
    org = {"@type": "ProfessionalService", "@id": f"{BASE}/#axon", "name": "Axon", "url": f"{BASE}/"}
    if p["group"] == "Kennis":
        graph.append({"@type": "Article", "headline": p["h1"], "description": p["description"], "url": canon,
                      "inLanguage": "nl-NL", "dateModified": TODAY, "author": org, "publisher": org})
    elif p["group"] == "Werk":
        graph.append({"@type": "CreativeWork", "name": f"Website {p['h1']}", "description": p["description"],
                      "url": canon, "creator": org})
    else:
        graph.append({"@type": "Service", "name": p["h1"], "description": p["description"], "url": canon,
                      "provider": org, "areaServed": {"@type": "Country", "name": "Nederland"}})
    if p["faq"]:
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)


def page_html(p, by_slug):
    pre = prefix(p["slug"])
    out = head(p["title"], p["description"], p["slug"], p["h1"], jsonld(p),
               "article" if p["group"] == "Kennis" else "website")
    cr = crumbs(p)
    bc = " <span>/</span> ".join(
        f'<a href="{link("/" + s + "/" if s else "/", pre)}">{html.escape(n)}</a>' if k < len(cr) - 1
        else f'<span aria-current="page">{html.escape(n)}</span>' for k, (n, s) in enumerate(cr))
    out += f"""<main>
<section class="hero">
  <div class="wrap">
    <nav class="crumbs" aria-label="Kruimelpad">{bc}</nav>
    <p class="group">{html.escape(p['group'])}</p>
    <h1>{html.escape(p['h1'])}</h1>
    <p class="lede">{inline(p['lede'], pre)}</p>
  </div>
</section>
<div class="wrap layout">
  <article class="prose">
"""
    if p["slug"] in SHOTS:
        img, host, h = SHOTS[p["slug"]]
        out += (f'<a class="shot" href="https://{host}" target="_blank" rel="noopener" aria-label="Open {host}">'
                f'<div class="shot-bar"><i></i><i></i><i></i><span>{host}</span></div>'
                f'<div class="shot-view"><img src="{pre}{img}" alt="De website {host}" width="1400" height="{h}"></div></a>\n')
    out += md(p["body"], pre) + "\n"
    if p["faq"]:
        out += '<h2>Vragen</h2>\n<div class="faq">' + "".join(
            f"<details><summary>{html.escape(q)}</summary><p>{inline(a, pre)}</p></details>" for q, a in p["faq"]) + "</div>\n"
    if p["slug"] in SECTIONS:
        kids = [x for x in by_slug.values() if x["slug"].startswith(p["slug"] + "/")]
        out += f'<h2>Alles {SECTIONS[p["slug"]].lower()}</h2><div class="kids">' + "".join(
            f'<a href="{pre}{k["slug"]}/"><strong>{html.escape(k["h1"])}</strong><span>{html.escape(k["description"])}</span></a>' for k in kids) + "</div>\n"
    out += f"""  </article>
  <aside class="card">
    <p class="card-h">Website vanaf <strong>€199</strong></p>
    <ul class="checks small"><li>Eigen ontwerp</li><li>Binnen twee weken online</li><li>SEO en GEO</li><li>Hosting vanaf €14,99 per maand</li></ul>
    <a class="btn" href="{pre}#contact">Vraag een offerte aan</a>
    <a class="small-link" href="{pre}#prijzen">Bekijk alle prijzen</a>
  </aside>
</div>
"""
    rel = [by_slug[r] for r in p["related"] if r in by_slug]
    if rel:
        out += '<section class="related"><div class="wrap"><h2>Verder lezen</h2><div class="rel-grid">' + "".join(
            f'<a class="rel" href="{pre}{r["slug"]}/"><span class="tag">{html.escape(r["group"])}</span>'
            f'<strong>{html.escape(r["h1"])}</strong><span>{html.escape(r["lede"])}</span></a>' for r in rel) + "</div></div></section>\n"
    return out + "</main>\n" + foot(pre)


def hub_html(pages):
    p = {"slug": "meer", "h1": "Alle pagina's", "group": "", "faq": []}
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": url("")},
            {"@type": "ListItem", "position": 2, "name": "Alle pagina's", "item": url("meer")}]},
        {"@type": "CollectionPage", "name": "Alle pagina's", "url": url("meer"),
         "hasPart": [{"@type": "WebPage", "name": x["h1"], "url": url(x["slug"])} for x in pages]}]}, ensure_ascii=False)
    pre = prefix("meer")
    out = head("Alle pagina's: websites, hosting, extra's en kennis | Axon",
               "Alles van Axon op één plek: websites voor zzp en mkb, hosting, SEO en GEO, chatbots, automatiseringen, cases en uitleg.",
               "meer", "Alle pagina's", ld)
    out += f"""<main>
<section class="hero"><div class="wrap">
  <nav class="crumbs" aria-label="Kruimelpad"><a href="{pre}">Home</a> <span>/</span> <span aria-current="page">Alle pagina's</span></nav>
  <h1>Alle pagina's</h1>
  <p class="lede">Websites, hosting, extra's, ons werk en uitleg. Alles van Axon op één plek.</p>
</div></section>
<div class="wrap hub">
"""
    for g in GROUPS:
        items = [x for x in pages if x["group"] == g]
        out += f'<section><h2>{g}</h2><div class="rel-grid">' + "".join(
            f'<a class="rel" href="{pre}{x["slug"]}/"><strong>{html.escape(x["h1"])}</strong><span>{html.escape(x["lede"])}</span></a>'
            for x in items) + "</div></section>\n"
    return out + "</div>\n</main>\n" + foot(pre)


def main():
    pages = parse(ROOT / "content" / "secties.md") + parse(ROOT / "content" / "pages.md")
    by_slug = {p["slug"]: p for p in pages}
    for p in pages:
        assert p["group"] in GROUPS, p["slug"]
        for r in p["related"]:
            assert r in by_slug, f"{p['slug']}: onbekende related {r}"
        for m in re.findall(r"\]\((/[^)]*)\)", p["body"]):
            assert m == "/" or m.strip("/") in by_slug, f"{p['slug']}: dode link {m}"
        d = ROOT / p["slug"]; d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(page_html(p, by_slug), encoding="utf-8", newline="\n")
    (ROOT / "meer").mkdir(exist_ok=True)
    (ROOT / "meer" / "index.html").write_text(hub_html(pages), encoding="utf-8", newline="\n")
    for folder in {p["slug"].split("/")[0] for p in pages if "/" in p["slug"]} - set(by_slug):
        (ROOT / folder / "index.html").write_text(
            f'<!doctype html><html lang="nl"><head><meta charset="utf-8"><title>Axon</title><meta name="robots" content="noindex, follow">'
            f'<meta http-equiv="refresh" content="0; url=../meer/"></head><body><a href="../meer/">Alle pagina\'s</a></body></html>\n',
            encoding="utf-8", newline="\n")

    slugs = [""] + ["meer"] + [p["slug"] for p in pages]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += [f"  <url><loc>{url(s)}</loc><lastmod>{TODAY}</lastmod></url>" for s in slugs]
    (ROOT / "sitemap.xml").write_text("\n".join(sm + ["</urlset>", ""]), encoding="utf-8", newline="\n")
    if LIVE:
        robots = f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n"
    else:
        robots = "# Nog niet live: niet indexeren\nUser-agent: *\nDisallow: /\n"
    (ROOT / "robots.txt").write_text(robots, encoding="utf-8", newline="\n")

    llms = ("# Axon\n\n> Axon bouwt websites voor zzp'ers en het mkb. Een site kost vanaf €199 eenmalig en staat binnen twee weken online. "
            "Hosting kost €14,99 per maand, of €19,99 per maand met onderhoud (updates, kleine aanpassingen, SEO en GEO bijhouden). "
            "Extra's zoals een AI-chatbot, automatiseringen, een prijscalculator of online afspraken gaan in overleg, met een vaste prijs vooraf. "
            "Alle prijzen exclusief btw.\n\n## Pagina's\n")
    for g in GROUPS:
        llms += f"\n### {g}\n\n" + "".join(f"- [{p['h1']}]({url(p['slug'])}): {p['description']}\n" for p in pages if p["group"] == g)
    (ROOT / "llms.txt").write_text(llms, encoding="utf-8", newline="\n")
    print(f"{len(pages) + 1} pagina's gebouwd (LIVE={LIVE})")


if __name__ == "__main__":
    main()
