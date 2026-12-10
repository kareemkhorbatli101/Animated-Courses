s=open('build_plan.js').read(); EM=chr(8212); AP=chr(39)
i=s.index('add(H2("10.2 What each depth buys"));')
j=s.index('add(H2("10.3 What would push it over"));')
NEW=('add(H2("10.2 Five, eight or ten volumes"));\n'
 'add(P("The run is dominated by a fixed cost and by stages whose wall clock is set by the slowest single agent rather than by how many are running. Cutting volumes therefore saves far less time than it looks like it should."));\n'
 'add(SP(100));\n'
 'add(TBL(["Stage","5 volumes","8 volumes","10 volumes"],[\n'
 '  ["Canon pack. Near-fixed: the grid, protocol, term bank, sandbox, section schema, artefact spec and spectrum must all exist whatever the count.","33 to 40 min","37 to 45 min","38 to 47 min"],\n'
 '  ["Research wave. Parallel, and the case families overlap heavily across volumes. Five volumes need six families rather than eight, with slightly narrower briefs.","40 to 48 min","44 to 56 min","45 to 60 min"],\n'
 '  ["Merge. Serial, and the one stage that scales close to linearly.","12 to 15 min","17 to 21 min","20 to 25 min"],\n'
 '  ["Writing wave. Parallel. Wall clock is set by the slowest volume ' + EM + ' SIE 611 or 603 ' + EM + ' which is in every scenario. Barely moves.","88 to 110 min","92 to 115 min","95 to 120 min"],\n'
 '  ["Verification. Parallel, read-heavy.","22 to 27 min","24 to 29 min","25 to 30 min"],\n'
 '  ["Return cycle. Parallel, partial.","18 to 24 min","20 to 27 min","20 to 30 min"],\n'
 '  ["Binding, Field Kit, archive.","14 to 18 min","17 to 22 min","20 to 25 min"],\n'
 '  ["TOTAL","3h47 to 4h42","4h11 to 5h15","4h23 to 5h37"],\n'
 '  ["Planning figure","4h15","4h45","5h00"],\n'
 '], [3660, 1900, 1900, 1900]));\n'
 'add(SP(140));\n'
 'add(P("The finding that matters: volumes six to ten cost about forty-five minutes in total. Five volumes do not take half as long as ten, they take about eighty-five per cent as long, because the canon pack is fixed, the research wave is parallel over overlapping case families, and the writing wave finishes when its slowest volume finishes rather than when the last of ten does.", {b:true}));\n'
 'add(SP(120));\n'
 'add(P("Consequence for the decision: if the window affords five volumes it very nearly affords eight, and cutting the volume count is close to the worst available lever for saving time. The good levers are stage overlap, below; the bad ones are quotas, which cost quality for twenty minutes."));\n\n'
 'add(H2("10.3 The one real saving: overlap stages 1 and 2"));\n'
 'add(P("The case agents do not need the grid resolved. They need the case taxonomy, the tier definitions and their family brief ' + EM + ' about twelve minutes of writing. Producing that first, launching the eight case agents, then finishing the rest of the canon pack while they work takes roughly twenty-five minutes off every scenario:"));\n'
 'add(SP(100));\n'
 'add(TBL(["","5 volumes","8 volumes","10 volumes"],[\n'
 '  ["With stage overlap","3h20 to 4h20","3h45 to 4h50","4h00 to 5h10"],\n'
 '], [3660, 1900, 1900, 1900]));\n'
 'add(SP(140));\n'
 'add(P("The risk is rework if the canon pack, once finished, contradicts something a case agent assumed. It is low: a case dossier is an evidence record ' + EM + ' tier, organisation, dates, source, what it can be made to teach ' + EM + ' and none of those fields depends on how the grid resolves."));\n'
 'add(SP(120));\n'
 'add(P("The floor. Nothing useful fits in three hours. Three volumes with overlap still runs about 3h05 to 3h55, because the writing wave alone is ninety minutes at its fastest and the canon pack cannot be skipped without losing the coherence the whole design depends on. If three hours is genuinely hard, the honest advice is to run five volumes and accept finishing at about 3h30 rather than to compress further.", {b:true}));\n\n')
s=s[:i]+NEW+s[j:]
s=s.replace('add(H2("10.3 What would push it over"));','add(H2("10.4 What would push it over"));')
s=s.replace('add(P("Then something gives, and it should be chosen rather than discovered. Three options, in order of how much I would recommend them."));','')
open('build_plan.js','w').write(s); print("ok")
