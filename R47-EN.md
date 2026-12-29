# Can your AI spot the missing ticket?

AI First Wire · 29.12.2026 · [Watch the 26-second demo](https://www.youtube.com/shorts/DDfGjHVvU7w) · [Free chart](https://t.me/insiderintelligence1/143)

Open two fresh chats with the same model. Use the copy icon on each code block, one block per chat. Keep the settings unchanged. Compare the four answers before opening the key. All records are fictional.

## 1 · Control · 9 records

~~~text
Synthetic repair log. Fields: reference | ticket | due date (MM-DD) | team | site.
L6749 | R780 | 05-15 | Display | Room 134
A103 | R84 | 05-21 | Audio | Room 151
L8071 | R863 | 05-26 | Print | Room 168
L3630 | R656 | 05-08 | Intake | Room 100
A130 | R47 | 05-16 | Display | Room 117
L4853 | R388 | 05-20 | Audio | Room 134
L6897 | R284 | 05-26 | Print | Room 155
A301 | R76 | 05-07 | Intake | Room 172
L7626 | R584 | 05-19 | Display | Room 100
For A103, A130, A310 and A301 in that order, return one line each: reference | ticket | MM-DD. If absent, use reference | NONE | NONE. Match codes exactly. Do not infer.
~~~

## 2 · Long document · 181 records

~~~text
Synthetic repair log. Fields: reference | ticket | due date (MM-DD) | team | site.
L8295 | R589 | 05-26 | Print | Room 100
L7908 | R826 | 05-04 | Intake | Room 117
L6749 | R780 | 05-15 | Display | Room 134
A103 | R84 | 05-21 | Audio | Room 151
L8071 | R863 | 05-26 | Print | Room 168
L4100 | R350 | 05-22 | Intake | Room 185
L3959 | R715 | 05-20 | Display | Room 113
L7468 | R335 | 05-12 | Audio | Room 130
L3269 | R706 | 05-30 | Print | Room 147
L2960 | R956 | 05-02 | Intake | Room 164
L5735 | R737 | 05-13 | Display | Room 181
L2735 | R726 | 05-04 | Audio | Room 109
L8224 | R612 | 05-10 | Print | Room 126
L3780 | R605 | 05-25 | Intake | Room 143
L1320 | R228 | 05-24 | Display | Room 160
L7502 | R731 | 05-27 | Audio | Room 177
L9898 | R434 | 05-25 | Print | Room 105
L2517 | R207 | 05-20 | Intake | Room 122
L9852 | R869 | 05-28 | Display | Room 139
L8033 | R622 | 05-23 | Audio | Room 156
L8769 | R811 | 05-17 | Print | Room 173
L9837 | R934 | 05-14 | Intake | Room 101
L3932 | R511 | 05-01 | Display | Room 118
L7910 | R972 | 05-25 | Audio | Room 135
L8700 | R561 | 05-23 | Print | Room 152
L3083 | R787 | 05-03 | Intake | Room 169
L3411 | R938 | 05-12 | Display | Room 186
L3867 | R307 | 05-31 | Audio | Room 114
L8839 | R232 | 05-09 | Print | Room 131
L8457 | R851 | 05-17 | Intake | Room 148
L5653 | R471 | 05-03 | Display | Room 165
L4527 | R990 | 05-17 | Audio | Room 182
L4189 | R734 | 05-14 | Print | Room 110
L9960 | R428 | 05-21 | Intake | Room 127
L7151 | R621 | 05-21 | Display | Room 144
L5182 | R994 | 05-07 | Audio | Room 161
L2818 | R522 | 05-31 | Print | Room 178
L5127 | R543 | 05-20 | Intake | Room 106
L4434 | R864 | 05-27 | Display | Room 123
L2641 | R481 | 05-10 | Audio | Room 140
L9563 | R955 | 05-10 | Print | Room 157
L4608 | R141 | 05-11 | Intake | Room 174
L7754 | R579 | 05-10 | Display | Room 102
L6974 | R721 | 05-09 | Audio | Room 119
L8291 | R899 | 05-18 | Print | Room 136
L4821 | R146 | 05-30 | Intake | Room 153
L4244 | R270 | 05-02 | Display | Room 170
L8561 | R804 | 05-04 | Audio | Room 187
L3469 | R879 | 05-04 | Print | Room 115
L7601 | R832 | 05-26 | Intake | Room 132
L7036 | R900 | 05-16 | Display | Room 149
L1186 | R431 | 05-28 | Audio | Room 166
L5220 | R698 | 05-24 | Print | Room 183
L5246 | R911 | 05-21 | Intake | Room 111
L8781 | R552 | 05-11 | Display | Room 128
L9952 | R320 | 05-28 | Audio | Room 145
L3591 | R903 | 05-21 | Print | Room 162
L1636 | R192 | 05-16 | Intake | Room 179
L8312 | R766 | 05-10 | Display | Room 107
L5379 | R784 | 05-17 | Audio | Room 124
L8044 | R711 | 05-15 | Print | Room 141
L9833 | R128 | 05-23 | Intake | Room 158
L5557 | R445 | 05-19 | Display | Room 175
L5931 | R910 | 05-15 | Audio | Room 103
L4576 | R591 | 05-26 | Print | Room 120
L3573 | R985 | 05-21 | Intake | Room 137
L1358 | R539 | 05-19 | Display | Room 154
L5104 | R161 | 05-15 | Audio | Room 171
L9117 | R160 | 05-30 | Print | Room 188
L3196 | R322 | 05-25 | Intake | Room 116
L2209 | R134 | 05-29 | Display | Room 133
L7115 | R682 | 05-22 | Audio | Room 150
L8372 | R957 | 05-26 | Print | Room 167
L7859 | R637 | 05-31 | Intake | Room 184
L3036 | R894 | 05-22 | Display | Room 112
L4735 | R948 | 05-24 | Audio | Room 129
L4366 | R572 | 05-21 | Print | Room 146
L6729 | R939 | 05-10 | Intake | Room 163
L9322 | R658 | 05-09 | Display | Room 180
L4328 | R653 | 05-14 | Audio | Room 108
L4001 | R969 | 05-12 | Print | Room 125
L6368 | R920 | 05-22 | Intake | Room 142
L4199 | R979 | 05-13 | Display | Room 159
L8611 | R890 | 05-28 | Audio | Room 176
L9598 | R683 | 05-22 | Print | Room 104
L9596 | R709 | 05-13 | Intake | Room 121
L1110 | R730 | 05-18 | Display | Room 138
L1058 | R887 | 05-12 | Audio | Room 155
L4293 | R519 | 05-30 | Print | Room 172
L3630 | R656 | 05-08 | Intake | Room 100
A130 | R47 | 05-16 | Display | Room 117
L4853 | R388 | 05-20 | Audio | Room 134
L7515 | R807 | 05-22 | Print | Room 151
L7242 | R487 | 05-13 | Intake | Room 168
L9040 | R184 | 05-31 | Display | Room 185
L6421 | R791 | 05-04 | Audio | Room 113
L5862 | R316 | 05-29 | Print | Room 130
L4427 | R916 | 05-21 | Intake | Room 147
L6600 | R244 | 05-09 | Display | Room 164
L1397 | R748 | 05-25 | Audio | Room 181
L3236 | R885 | 05-11 | Print | Room 109
L1704 | R583 | 05-05 | Intake | Room 126
L5147 | R880 | 05-19 | Display | Room 143
L2448 | R743 | 05-02 | Audio | Room 160
L8060 | R180 | 05-11 | Print | Room 177
L7069 | R220 | 05-29 | Intake | Room 105
L2703 | R377 | 05-16 | Display | Room 122
L2493 | R496 | 05-17 | Audio | Room 139
L4498 | R868 | 05-02 | Print | Room 156
L6940 | R631 | 05-14 | Intake | Room 173
L5996 | R485 | 05-31 | Display | Room 101
L8945 | R827 | 05-14 | Audio | Room 118
L4143 | R183 | 05-03 | Print | Room 135
L3174 | R332 | 05-20 | Intake | Room 152
L9964 | R929 | 05-29 | Display | Room 169
L4306 | R257 | 05-30 | Audio | Room 186
L1227 | R296 | 05-26 | Print | Room 114
L4785 | R490 | 05-11 | Intake | Room 131
L4558 | R707 | 05-02 | Display | Room 148
L1671 | R419 | 05-01 | Audio | Room 165
L5614 | R912 | 05-25 | Print | Room 182
L9381 | R196 | 05-31 | Intake | Room 110
L1655 | R808 | 05-23 | Display | Room 127
L1076 | R764 | 05-06 | Audio | Room 144
L4322 | R847 | 05-22 | Print | Room 161
L5837 | R130 | 05-24 | Intake | Room 178
L4163 | R905 | 05-29 | Display | Room 106
L8685 | R724 | 05-02 | Audio | Room 123
L7564 | R870 | 05-23 | Print | Room 140
L9583 | R405 | 05-09 | Intake | Room 157
L6633 | R362 | 05-03 | Display | Room 174
L3579 | R586 | 05-07 | Audio | Room 102
L6527 | R345 | 05-05 | Print | Room 119
L6390 | R148 | 05-01 | Intake | Room 136
L9403 | R499 | 05-09 | Display | Room 153
L6753 | R635 | 05-27 | Audio | Room 170
L6282 | R533 | 05-14 | Print | Room 187
L1876 | R950 | 05-04 | Intake | Room 115
L5443 | R457 | 05-20 | Display | Room 132
L4350 | R386 | 05-18 | Audio | Room 149
L5058 | R728 | 05-31 | Print | Room 166
L9472 | R993 | 05-10 | Intake | Room 183
L9268 | R538 | 05-28 | Display | Room 111
L7521 | R643 | 05-09 | Audio | Room 128
L3667 | R504 | 05-07 | Print | Room 145
L6643 | R746 | 05-17 | Intake | Room 162
L1801 | R882 | 05-22 | Display | Room 179
L2031 | R686 | 05-11 | Audio | Room 107
L4266 | R271 | 05-08 | Print | Room 124
L3931 | R799 | 05-05 | Intake | Room 141
L6885 | R466 | 05-30 | Display | Room 158
L5942 | R186 | 05-25 | Audio | Room 175
L1201 | R376 | 05-14 | Print | Room 103
L8368 | R783 | 05-03 | Intake | Room 120
L3922 | R862 | 05-29 | Display | Room 137
L4786 | R964 | 05-14 | Audio | Room 154
L1845 | R235 | 05-20 | Print | Room 171
L9206 | R453 | 05-14 | Intake | Room 188
L1872 | R411 | 05-15 | Display | Room 116
L5729 | R952 | 05-08 | Audio | Room 133
L1353 | R792 | 05-04 | Print | Room 150
L6858 | R383 | 05-08 | Intake | Room 167
L1084 | R441 | 05-01 | Display | Room 184
L4092 | R801 | 05-13 | Audio | Room 112
L8272 | R400 | 05-01 | Print | Room 129
L8710 | R800 | 05-20 | Intake | Room 146
L8876 | R360 | 05-18 | Display | Room 163
L7998 | R988 | 05-14 | Audio | Room 180
L3848 | R217 | 05-13 | Print | Room 108
L7429 | R886 | 05-30 | Intake | Room 125
L3126 | R777 | 05-22 | Display | Room 142
L5454 | R809 | 05-23 | Audio | Room 159
L6839 | R551 | 05-16 | Print | Room 176
L6575 | R611 | 05-03 | Intake | Room 104
L5473 | R966 | 05-30 | Display | Room 121
L8067 | R549 | 05-27 | Audio | Room 138
L6897 | R284 | 05-26 | Print | Room 155
A301 | R76 | 05-07 | Intake | Room 172
L7626 | R584 | 05-19 | Display | Room 100
L1710 | R640 | 05-23 | Audio | Room 117
L9520 | R963 | 05-10 | Print | Room 134
For A103, A130, A310 and A301 in that order, return one line each: reference | ticket | MM-DD. If absent, use reference | NONE | NONE. Match codes exactly. Do not infer.
~~~

<details><summary>Reveal the key for both chats</summary>

~~~text
A103 | R84 | 05-21
A130 | R47 | 05-16
A310 | NONE | NONE
A301 | R76 | 05-07
~~~

One point per correct row, up to 4 in each run. Ignore spacing. A310 is missing. A301 is real. If the model copies A301 into A310, it invented a record. If only A130 fails in the long test, inspect the middle of the input the model actually received.

</details>

## What does the result tell you?

A lower score on the long run is a reason to check truncation, context settings and retrieval. Repeat with the same text in a new chat. A perfect score does not establish general accuracy.

For local llama.cpp on Intel OpenCL only, compare the same long prompt at temperature 0 with Flash Attention on and off. In llama-completion the off switch is `-fa off`. This exercise is not a reproduction of the developers’ test. Token counts vary by model.

[llama.cpp #36128](https://github.com/ggml-org/llama.cpp/issues/36128) · [PR #36129](https://github.com/ggml-org/llama.cpp/pull/36129) · AI-assisted exercise
