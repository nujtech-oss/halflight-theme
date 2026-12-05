"""Generates themes/*.json for Nujtech Halflight from the palettes below."""
import json, os, sys
OUT = sys.argv[1]

def a(hex_, alpha):  # append alpha (0-1) to #rrggbb
    return hex_ + '%02x' % round(alpha * 255)

PAL = {
 'slate': dict(name='Halflight Slate', type='dark',
   bg='#43474f', side='#3b3f46', act='#34373d', panel='#3d4148', status='#2f3237', statusInk='#c9ced6',
   border='#2f3238', ink='#e4e7ec', dim='#a3aab4', gutter='#868d98', linehl='#4a4f58', sel='#5b6476',
   listsel='#4a505a', hover='#474b53', input='#383b42', widget='#3a3e45', accent='#8fc4f6', accentInk='#1d2128',
   kw='#efbb9f', fn='#b9e4fd', str='#d5facc', num='#c6c97f', ty='#dfa9da', prop='#8acbb7', cm='#afb7c2', op='#c4cad3',
   err='#f2a5a5', warn='#e3cd8b', info='#9cc6f2', ok='#a8d8a0',
   ansi=dict(Black='#2f3237', Red='#f0a5a5', Green='#b5dca8', Yellow='#e3cd8b', Blue='#9cc6f2', Magenta='#dfa9da', Cyan='#8acbb7', White='#d3d7dd',
             BrightBlack='#868d98', BrightRed='#f6bcbc', BrightGreen='#d5facc', BrightYellow='#efdca6', BrightBlue='#b9e4fd', BrightMagenta='#ecc4e8', BrightCyan='#a6e3d0', BrightWhite='#eef0f3')),
 'mist': dict(name='Halflight Mist', type='light',
   bg='#c5c8cc', side='#b9bcc1', act='#adb1b6', panel='#bec1c6', status='#a4a8ae', statusInk='#1f232a',
   border='#a3a7ad', ink='#1d2128', dim='#454b54', gutter='#575d66', linehl='#bcc0c5', sel='#a6b3c8',
   listsel='#aab0b8', hover='#b4b8bd', input='#d0d3d6', widget='#bfc2c7', accent='#21246c', accentInk='#eef0f3',
   kw='#541750', fn='#21246c', str='#284107', num='#6a473d', ty='#4e3b76', prop='#015455', cm='#474e57', op='#30353d',
   err='#8a1c1c', warn='#6a4a00', info='#21246c', ok='#284107',
   ansi=dict(Black='#1d2128', Red='#8a1c1c', Green='#284107', Yellow='#6a4a00', Blue='#21246c', Magenta='#541750', Cyan='#015455', White='#4f555e',
             BrightBlack='#454b54', BrightRed='#6e1515', BrightGreen='#1f3305', BrightYellow='#553b00', BrightBlue='#191b55', BrightMagenta='#43123f', BrightCyan='#014243', BrightWhite='#2a2f36')),
}

def colors(p):
    c = {
     'focusBorder': a(p['accent'], .7), 'foreground': p['ink'], 'descriptionForeground': p['dim'], 'errorForeground': p['err'],
     'icon.foreground': p['dim'], 'widget.shadow': '#00000033', 'selection.background': a(p['accent'], .35),
     'textLink.foreground': p['accent'] if p['type']=='light' else p['fn'], 'textLink.activeForeground': p['ink'],
     'textBlockQuote.background': p['side'], 'textBlockQuote.border': p['border'], 'textCodeBlock.background': p['side'], 'textPreformat.foreground': p['prop'],
     'button.background': p['accent'], 'button.foreground': p['accentInk'], 'button.hoverBackground': a(p['accent'], .85),
     'button.secondaryBackground': p['listsel'], 'button.secondaryForeground': p['ink'], 'button.secondaryHoverBackground': p['sel'],
     'badge.background': p['accent'], 'badge.foreground': p['accentInk'],
     'checkbox.background': p['input'], 'checkbox.border': p['border'], 'checkbox.foreground': p['ink'],
     'dropdown.background': p['input'], 'dropdown.border': p['border'], 'dropdown.foreground': p['ink'], 'dropdown.listBackground': p['widget'],
     'input.background': p['input'], 'input.border': p['border'], 'input.foreground': p['ink'], 'input.placeholderForeground': p['gutter'],
     'inputOption.activeBorder': p['accent'], 'inputOption.activeBackground': a(p['accent'], .2),
     'inputValidation.errorBorder': p['err'], 'inputValidation.errorBackground': p['widget'], 'inputValidation.warningBorder': p['warn'], 'inputValidation.warningBackground': p['widget'], 'inputValidation.infoBorder': p['info'], 'inputValidation.infoBackground': p['widget'],
     'scrollbar.shadow': '#00000022', 'scrollbarSlider.background': a(p['gutter'], .3), 'scrollbarSlider.hoverBackground': a(p['gutter'], .45), 'scrollbarSlider.activeBackground': a(p['gutter'], .6),
     'progressBar.background': p['accent'],
     'list.activeSelectionBackground': p['listsel'], 'list.activeSelectionForeground': p['ink'], 'list.inactiveSelectionBackground': p['hover'], 'list.inactiveSelectionForeground': p['ink'],
     'list.hoverBackground': p['hover'], 'list.hoverForeground': p['ink'], 'list.focusOutline': a(p['accent'], .6), 'list.highlightForeground': p['accent'] if p['type']=='light' else p['fn'],
     'list.errorForeground': p['err'], 'list.warningForeground': p['warn'], 'list.dropBackground': a(p['accent'], .2),
     'tree.indentGuidesStroke': a(p['gutter'], .4),
     'activityBar.background': p['act'], 'activityBar.foreground': p['ink'], 'activityBar.inactiveForeground': p['gutter'], 'activityBar.border': p['border'], 'activityBar.activeBorder': p['accent'],
     'activityBarBadge.background': p['accent'], 'activityBarBadge.foreground': p['accentInk'],
     'sideBar.background': p['side'], 'sideBar.foreground': p['ink'], 'sideBar.border': p['border'], 'sideBarTitle.foreground': p['dim'],
     'sideBarSectionHeader.background': p['side'], 'sideBarSectionHeader.foreground': p['dim'], 'sideBarSectionHeader.border': p['border'],
     'editorGroup.border': p['border'], 'editorGroupHeader.tabsBackground': p['side'], 'editorGroupHeader.tabsBorder': p['border'], 'editorGroupHeader.noTabsBackground': p['bg'],
     'tab.activeBackground': p['bg'], 'tab.activeForeground': p['ink'], 'tab.activeBorderTop': p['accent'], 'tab.border': p['border'],
     'tab.inactiveBackground': p['side'], 'tab.inactiveForeground': p['dim'], 'tab.hoverBackground': p['hover'], 'tab.unfocusedActiveForeground': p['dim'], 'tab.unfocusedActiveBorderTop': p['gutter'],
     'tab.activeModifiedBorder': p['warn'], 'breadcrumb.foreground': p['dim'], 'breadcrumb.focusForeground': p['ink'], 'breadcrumb.activeSelectionForeground': p['ink'], 'breadcrumbPicker.background': p['widget'],
     'editor.background': p['bg'], 'editor.foreground': p['ink'],
     'editorLineNumber.foreground': p['gutter'], 'editorLineNumber.activeForeground': p['ink'],
     'editorCursor.foreground': p['accent'], 'editor.selectionBackground': p['sel'], 'editor.inactiveSelectionBackground': a(p['sel'], .6),
     'editor.selectionHighlightBackground': a(p['sel'], .5), 'editor.wordHighlightBackground': a(p['sel'], .45), 'editor.wordHighlightStrongBackground': a(p['sel'], .7),
     'editor.findMatchBackground': a(p['warn'], .45), 'editor.findMatchHighlightBackground': a(p['warn'], .22), 'editor.findRangeHighlightBackground': a(p['sel'], .3),
     'editor.hoverHighlightBackground': a(p['sel'], .35), 'editor.lineHighlightBackground': p['linehl'], 'editor.lineHighlightBorder': '#00000000',
     'editor.rangeHighlightBackground': a(p['sel'], .25), 'editorWhitespace.foreground': a(p['gutter'], .45),
     'editorIndentGuide.background1': a(p['gutter'], .25), 'editorIndentGuide.activeBackground1': a(p['gutter'], .6),
     'editorRuler.foreground': a(p['gutter'], .3), 'editorCodeLens.foreground': p['gutter'],
     'editorBracketMatch.background': a(p['accent'], .18), 'editorBracketMatch.border': a(p['accent'], .6),
     'editorBracketHighlight.foreground1': p['op'], 'editorBracketHighlight.foreground2': p['fn'], 'editorBracketHighlight.foreground3': p['ty'], 'editorBracketHighlight.foreground4': p['prop'], 'editorBracketHighlight.foreground5': p['kw'], 'editorBracketHighlight.foreground6': p['num'],
     'editorBracketHighlight.unexpectedBracket.foreground': p['err'],
     'editorError.foreground': p['err'], 'editorWarning.foreground': p['warn'], 'editorInfo.foreground': p['info'], 'editorHint.foreground': p['ok'],
     'editorGutter.background': p['bg'], 'editorGutter.modifiedBackground': p['warn'], 'editorGutter.addedBackground': p['ok'], 'editorGutter.deletedBackground': p['err'],
     'editorOverviewRuler.border': '#00000000', 'editorOverviewRuler.errorForeground': p['err'], 'editorOverviewRuler.warningForeground': p['warn'], 'editorOverviewRuler.infoForeground': p['info'],
     'editorOverviewRuler.modifiedForeground': a(p['warn'], .7), 'editorOverviewRuler.addedForeground': a(p['ok'], .7), 'editorOverviewRuler.deletedForeground': a(p['err'], .7),
     'editorWidget.background': p['widget'], 'editorWidget.foreground': p['ink'], 'editorWidget.border': p['border'],
     'editorSuggestWidget.background': p['widget'], 'editorSuggestWidget.border': p['border'], 'editorSuggestWidget.foreground': p['ink'], 'editorSuggestWidget.selectedBackground': p['listsel'], 'editorSuggestWidget.highlightForeground': p['accent'] if p['type']=='light' else p['fn'],
     'editorHoverWidget.background': p['widget'], 'editorHoverWidget.border': p['border'],
     'editorInlayHint.background': a(p['listsel'], .6), 'editorInlayHint.foreground': p['dim'],
     'peekView.border': p['accent'], 'peekViewEditor.background': p['side'], 'peekViewResult.background': p['widget'], 'peekViewTitle.background': p['widget'],
     'peekViewEditor.matchHighlightBackground': a(p['warn'], .35), 'peekViewResult.matchHighlightBackground': a(p['warn'], .35), 'peekViewResult.selectionBackground': p['listsel'],
     'diffEditor.insertedTextBackground': a(p['ok'], .2), 'diffEditor.removedTextBackground': a(p['err'], .2),
     'diffEditor.insertedLineBackground': a(p['ok'], .1), 'diffEditor.removedLineBackground': a(p['err'], .1),
     'merge.currentHeaderBackground': a(p['ok'], .4), 'merge.currentContentBackground': a(p['ok'], .15), 'merge.incomingHeaderBackground': a(p['info'], .4), 'merge.incomingContentBackground': a(p['info'], .15),
     'panel.background': p['panel'], 'panel.border': p['border'], 'panelTitle.activeForeground': p['ink'], 'panelTitle.inactiveForeground': p['gutter'], 'panelTitle.activeBorder': p['ink'],
     'statusBar.background': p['status'], 'statusBar.foreground': p['statusInk'], 'statusBar.border': p['border'],
     'statusBar.debuggingBackground': p['kw'], 'statusBar.debuggingForeground': p['bg'] if p['type']=='dark' else p['accentInk'],
     'statusBar.noFolderBackground': p['status'], 'statusBarItem.hoverBackground': a(p['ink'], .1), 'statusBarItem.remoteBackground': p['accent'], 'statusBarItem.remoteForeground': p['accentInk'],
     'titleBar.activeBackground': p['act'], 'titleBar.activeForeground': p['ink'], 'titleBar.inactiveBackground': p['act'], 'titleBar.inactiveForeground': p['gutter'], 'titleBar.border': p['border'],
     'menu.background': p['widget'], 'menu.foreground': p['ink'], 'menu.selectionBackground': p['listsel'], 'menu.selectionForeground': p['ink'], 'menu.separatorBackground': p['border'], 'menubar.selectionBackground': p['hover'],
     'commandCenter.background': p['input'], 'commandCenter.foreground': p['dim'], 'commandCenter.border': p['border'],
     'quickInput.background': p['widget'], 'quickInput.foreground': p['ink'], 'quickInputList.focusBackground': p['listsel'], 'pickerGroup.foreground': p['accent'] if p['type']=='light' else p['fn'], 'pickerGroup.border': p['border'],
     'notifications.background': p['widget'], 'notifications.foreground': p['ink'], 'notifications.border': p['border'], 'notificationCenterHeader.background': p['side'],
     'notificationsErrorIcon.foreground': p['err'], 'notificationsWarningIcon.foreground': p['warn'], 'notificationsInfoIcon.foreground': p['info'],
     'gitDecoration.modifiedResourceForeground': p['warn'], 'gitDecoration.addedResourceForeground': p['ok'], 'gitDecoration.untrackedResourceForeground': p['prop'],
     'gitDecoration.deletedResourceForeground': p['err'], 'gitDecoration.conflictingResourceForeground': p['ty'], 'gitDecoration.ignoredResourceForeground': p['gutter'],
     'terminal.background': p['panel'], 'terminal.foreground': p['ink'], 'terminalCursor.foreground': p['accent'], 'terminal.selectionBackground': p['sel'],
     'minimap.background': p['bg'], 'minimap.selectionHighlight': a(p['sel'], .8), 'minimapSlider.background': a(p['gutter'], .2),
     'debugToolBar.background': p['widget'], 'welcomePage.tileBackground': p['side'], 'walkThrough.embeddedEditorBackground': p['side'],
     'settings.headerForeground': p['ink'], 'settings.modifiedItemIndicator': p['accent'],
     'charts.foreground': p['ink'], 'charts.red': p['err'], 'charts.yellow': p['warn'], 'charts.green': p['ok'], 'charts.blue': p['info'], 'charts.purple': p['ty'], 'charts.orange': p['kw'],
    }
    for k, v in p['ansi'].items():
        c['terminal.ansi' + k] = v
    c.update(newer_ui(p))
    return c

def newer_ui(p):
    """Colours for VS Code UI added after 1.70: sticky scroll, chat, testing, notebooks, SCM graph and more."""
    light = p['type'] == 'light'
    hi = p['accent'] if light else p['fn']          # highlight ink that reads on both themes
    onInk = p['accentInk']                          # text on a filled accent/status colour
    br = [p['op'], p['fn'], p['ty'], p['prop'], p['kw'], p['num']]
    c = {}
    for i, col in enumerate(br, 1):
        c[f'editorBracketPairGuide.background{i}'] = a(col, .25)
        c[f'editorBracketPairGuide.activeBackground{i}'] = a(col, .65)
    c.update({
     # editor extras
     'editorStickyScroll.background': p['bg'], 'editorStickyScroll.border': p['border'], 'editorStickyScroll.shadow': '#00000033', 'editorStickyScrollHover.background': p['hover'],
     'editorGhostText.foreground': p['dim'], 'editorGhostText.background': '#00000000',
     'editorLightBulb.foreground': p['warn'], 'editorLightBulbAutoFix.foreground': hi, 'editorLightBulbAi.foreground': p['ty'],
     'editorHoverWidget.foreground': p['ink'], 'editorHoverWidget.highlightForeground': hi, 'editorHoverWidget.statusBarBackground': p['side'],
     'editorUnicodeHighlight.border': p['warn'], 'editorUnicodeHighlight.background': a(p['warn'], .15),
     'editorWatermark.foreground': p['gutter'], 'editorLink.activeForeground': hi, 'editor.linkedEditingBackground': a(p['accent'], .15),
     'editorGroup.dropBackground': a(p['accent'], .15), 'editorMarkerNavigation.background': p['widget'],
     'editorMarkerNavigationError.background': p['err'], 'editorMarkerNavigationWarning.background': p['warn'], 'editorMarkerNavigationInfo.background': p['info'],
     'minimap.findMatchHighlight': a(p['warn'], .6), 'minimap.errorHighlight': a(p['err'], .7), 'minimap.warningHighlight': a(p['warn'], .7),
     'minimapGutter.addedBackground': p['ok'], 'minimapGutter.modifiedBackground': p['warn'], 'minimapGutter.deletedBackground': p['err'],
     'keybindingLabel.background': a(p['listsel'], .6), 'keybindingLabel.foreground': p['ink'], 'keybindingLabel.border': p['border'], 'keybindingLabel.bottomBorder': p['border'],
     'toolbar.hoverBackground': a(p['ink'], .08), 'sash.hoverBorder': p['accent'], 'profileBadge.background': p['listsel'], 'profileBadge.foreground': p['ink'],
     'banner.background': p['listsel'], 'banner.foreground': p['ink'], 'banner.iconForeground': p['info'],
     'activityBarTop.foreground': p['ink'], 'activityBarTop.inactiveForeground': p['gutter'], 'activityBarTop.activeBorder': p['accent'],
     'statusBarItem.errorBackground': p['err'], 'statusBarItem.errorForeground': onInk, 'statusBarItem.warningBackground': p['warn'], 'statusBarItem.warningForeground': onInk,
     'statusBarItem.prominentBackground': a(p['ink'], .12), 'statusBarItem.prominentHoverBackground': a(p['ink'], .18),
     'problemsErrorIcon.foreground': p['err'], 'problemsWarningIcon.foreground': p['warn'], 'problemsInfoIcon.foreground': p['info'],
     # chat and inline chat
     'chat.requestBackground': a(p['side'], .6), 'chat.requestBorder': p['border'], 'chat.avatarBackground': p['listsel'], 'chat.avatarForeground': p['ink'],
     'chat.slashCommandBackground': a(p['accent'], .2), 'chat.slashCommandForeground': hi, 'chat.editedFileForeground': p['warn'],
     'inlineChat.background': p['widget'], 'inlineChat.border': p['border'], 'inlineChat.foreground': p['ink'], 'inlineChat.shadow': '#00000033',
     'inlineChatInput.background': p['input'], 'inlineChatInput.border': p['border'], 'inlineChatInput.focusBorder': a(p['accent'], .7), 'inlineChatInput.placeholderForeground': p['gutter'],
     'inlineChatDiff.inserted': a(p['ok'], .15), 'inlineChatDiff.removed': a(p['err'], .15),
     # diffs
     'diffEditor.border': p['border'], 'diffEditor.diagonalFill': a(p['gutter'], .25),
     'diffEditor.unchangedRegionBackground': p['side'], 'diffEditor.unchangedRegionForeground': p['dim'], 'diffEditor.unchangedCodeBackground': a(p['side'], .5),
     'diffEditorGutter.insertedLineBackground': a(p['ok'], .2), 'diffEditorGutter.removedLineBackground': a(p['err'], .2),
     'diffEditorOverview.insertedForeground': a(p['ok'], .7), 'diffEditorOverview.removedForeground': a(p['err'], .7),
     'multiDiffEditor.background': p['bg'], 'multiDiffEditor.headerBackground': p['side'], 'multiDiffEditor.border': p['border'],
     # source control
     'gitDecoration.stageModifiedResourceForeground': p['warn'], 'gitDecoration.stageDeletedResourceForeground': p['err'],
     'gitDecoration.renamedResourceForeground': p['prop'], 'gitDecoration.submoduleResourceForeground': p['info'],
     'scmGraph.foreground1': p['fn'], 'scmGraph.foreground2': p['kw'], 'scmGraph.foreground3': p['ty'], 'scmGraph.foreground4': p['prop'], 'scmGraph.foreground5': p['num'],
     'scmGraph.historyItemRefColor': hi, 'scmGraph.historyItemRemoteRefColor': p['ty'], 'scmGraph.historyItemBaseRefColor': p['kw'],
     'scmGraph.historyItemHoverDefaultLabelForeground': p['ink'], 'scmGraph.historyItemHoverLabelForeground': onInk,
     # terminal
     'terminal.border': p['border'], 'terminal.inactiveSelectionBackground': a(p['sel'], .6),
     'terminal.findMatchBackground': a(p['warn'], .45), 'terminal.findMatchHighlightBackground': a(p['warn'], .22),
     'terminalCommandDecoration.defaultBackground': p['gutter'], 'terminalCommandDecoration.successBackground': p['ok'], 'terminalCommandDecoration.errorBackground': p['err'],
     'terminalOverviewRuler.cursorForeground': p['accent'], 'terminalStickyScroll.background': p['panel'], 'terminalStickyScrollHover.background': p['hover'],
     # testing and coverage
     'testing.iconPassed': p['ok'], 'testing.iconFailed': p['err'], 'testing.iconErrored': p['err'], 'testing.iconQueued': p['warn'],
     'testing.iconUnset': p['dim'], 'testing.iconSkipped': p['dim'], 'testing.runAction': p['ok'], 'testing.peekBorder': p['err'], 'testing.peekHeaderBackground': a(p['err'], .1),
     'testing.message.error.decorationForeground': p['err'], 'testing.message.info.decorationForeground': p['info'],
     'testing.coveredBackground': a(p['ok'], .15), 'testing.uncoveredBackground': a(p['err'], .15),
     'testing.coveredGutterBackground': a(p['ok'], .5), 'testing.uncoveredGutterBackground': a(p['err'], .5),
     # debugging
     'editor.stackFrameHighlightBackground': a(p['warn'], .2), 'editor.focusedStackFrameHighlightBackground': a(p['ok'], .2),
     'debugIcon.breakpointForeground': p['err'], 'debugIcon.breakpointDisabledForeground': p['gutter'], 'debugIcon.breakpointUnverifiedForeground': p['warn'],
     'debugIcon.breakpointCurrentStackframeForeground': p['warn'], 'debugIcon.breakpointStackframeForeground': p['ok'],
     'debugIcon.startForeground': p['ok'], 'debugIcon.pauseForeground': p['info'], 'debugIcon.stopForeground': p['err'], 'debugIcon.disconnectForeground': p['err'],
     'debugIcon.restartForeground': p['ok'], 'debugIcon.stepOverForeground': p['info'], 'debugIcon.stepIntoForeground': p['info'], 'debugIcon.stepOutForeground': p['info'],
     'debugIcon.continueForeground': p['info'], 'debugIcon.stepBackForeground': p['info'],
     'debugTokenExpression.name': p['prop'], 'debugTokenExpression.value': p['ink'], 'debugTokenExpression.string': p['str'],
     'debugTokenExpression.boolean': p['num'], 'debugTokenExpression.number': p['num'], 'debugTokenExpression.error': p['err'],
     'debugView.stateLabelForeground': p['ink'], 'debugView.stateLabelBackground': a(p['listsel'], .8), 'debugView.valueChangedHighlight': p['warn'],
     'debugConsole.infoForeground': p['info'], 'debugConsole.warningForeground': p['warn'], 'debugConsole.errorForeground': p['err'],
     'debugConsole.sourceForeground': p['dim'], 'debugConsoleInputIcon.foreground': hi,
     # notebooks
     'notebook.cellBorderColor': p['border'], 'notebook.cellEditorBackground': p['side'], 'notebook.focusedEditorBorder': a(p['accent'], .6),
     'notebook.focusedCellBorder': a(p['accent'], .6), 'notebook.selectedCellBackground': a(p['listsel'], .5), 'notebook.cellHoverBackground': a(p['hover'], .5),
     'notebook.outputContainerBackgroundColor': p['side'], 'notebook.cellStatusBarItemHoverBackground': a(p['ink'], .08),
     'notebookStatusSuccessIcon.foreground': p['ok'], 'notebookStatusErrorIcon.foreground': p['err'], 'notebookStatusRunningIcon.foreground': p['info'],
     # outline / breadcrumb / suggest symbol icons
     **{f'symbolIcon.{k}Foreground': p[v] for k, v in {
        'array': 'prop', 'boolean': 'num', 'class': 'ty', 'color': 'kw', 'constant': 'num', 'constructor': 'fn', 'enumerator': 'ty',
        'enumeratorMember': 'num', 'event': 'warn', 'field': 'prop', 'file': 'dim', 'folder': 'dim', 'function': 'fn', 'interface': 'ty',
        'key': 'prop', 'keyword': 'kw', 'method': 'fn', 'module': 'ty', 'namespace': 'ty', 'null': 'num', 'number': 'num', 'object': 'ty',
        'operator': 'op', 'package': 'ty', 'property': 'prop', 'reference': 'fn', 'snippet': 'dim', 'string': 'str', 'struct': 'ty',
        'text': 'ink', 'typeParameter': 'ty', 'unit': 'num', 'variable': 'ink'}.items()},
    })
    return c

def tokens(p):
    t = lambda name, scope, fg, style=None: {'name': name, 'scope': scope, 'settings': dict(foreground=fg, **({'fontStyle': style} if style is not None else {}))}
    return [
     t('Comments', ['comment', 'punctuation.definition.comment', 'string.comment'], p['cm'], 'italic'),
     t('Strings', ['string', 'string.quoted', 'string.template', 'punctuation.definition.string'], p['str']),
     t('Escapes and regex', ['constant.character.escape', 'string.regexp', 'constant.other.character-class'], p['prop']),
     t('Numbers and constants', ['constant.numeric', 'constant.language', 'constant.other', 'variable.other.constant', 'support.constant', 'keyword.other.unit'], p['num']),
     t('Keywords', ['keyword', 'storage', 'storage.type', 'storage.modifier', 'keyword.control', 'keyword.operator.new', 'keyword.operator.expression', 'keyword.operator.logical.python', 'variable.language.this', 'variable.language.self'], p['kw']),
     t('Operators and punctuation', ['keyword.operator', 'punctuation', 'meta.brace', 'punctuation.separator', 'punctuation.terminator'], p['op']),
     t('Functions', ['entity.name.function', 'support.function', 'meta.function-call entity.name.function', 'variable.function'], p['fn']),
     t('Types and classes', ['entity.name.type', 'entity.name.class', 'entity.other.inherited-class', 'support.type', 'support.class', 'storage.type.primitive', 'entity.name.namespace', 'entity.name.type.interface'], p['ty']),
     t('Properties and keys', ['variable.other.property', 'variable.other.object.property', 'support.type.property-name', 'meta.object-literal.key', 'support.variable.property', 'entity.name.tag.yaml', 'meta.mapping.key'], p['prop']),
     t('Variables and parameters', ['variable', 'variable.parameter', 'meta.definition.variable'], p['ink']),
     t('Decorators', ['meta.decorator', 'entity.name.function.decorator', 'punctuation.decorator'], p['ty'], 'italic'),
     t('HTML and JSX tags', ['entity.name.tag', 'punctuation.definition.tag', 'support.class.component'], p['kw']),
     t('Attributes', ['entity.other.attribute-name'], p['prop']),
     t('CSS selectors', ['entity.other.attribute-name.class.css', 'entity.other.attribute-name.id.css', 'entity.name.tag.css'], p['fn']),
     t('CSS property values', ['support.constant.property-value', 'meta.property-value'], p['num']),
     t('Markdown headings', ['markup.heading', 'entity.name.section', 'punctuation.definition.heading'], p['fn'], 'bold'),
     t('Markdown bold', ['markup.bold'], p['kw'], 'bold'),
     t('Markdown italic', ['markup.italic'], p['ty'], 'italic'),
     t('Markdown code', ['markup.inline.raw', 'markup.fenced_code', 'markup.raw'], p['str']),
     t('Markdown links', ['markup.underline.link', 'string.other.link'], p['prop'], 'underline'),
     t('Markdown quotes and lists', ['markup.quote', 'punctuation.definition.list.begin'], p['dim']),
     t('Diff inserted', ['markup.inserted'], p['ok']),
     t('Diff deleted', ['markup.deleted'], p['err']),
     t('Diff changed', ['markup.changed'], p['warn']),
     t('Template expressions', ['punctuation.definition.template-expression', 'punctuation.section.embedded', 'meta.embedded.line punctuation.section'], p['kw']),
     t('Doc comment tags', ['storage.type.class.jsdoc', 'storage.type.class.doxygen', 'keyword.other.phpdoc', 'punctuation.definition.block.tag.jsdoc', 'comment.block.documentation storage.type'], p['cm'], 'bold italic'),
     t('Doc comment types and names', ['comment.block.documentation entity.name.type', 'entity.name.type.instance.jsdoc', 'variable.other.jsdoc', 'comment.block.documentation variable'], p['cm'], 'italic'),
     t('Rust lifetimes and labels', ['storage.modifier.lifetime', 'entity.name.type.lifetime', 'punctuation.definition.lifetime', 'entity.name.label', 'punctuation.definition.label'], p['prop'], 'italic'),
     t('Characters', ['constant.character', 'string.quoted.single.char'], p['str']),
     t('CSS important and units', ['keyword.other.important', 'keyword.other.unit.css'], p['kw']),
     t('Diff headers', ['meta.diff.header', 'meta.diff.range', 'meta.diff.index', 'punctuation.definition.from-file.diff', 'punctuation.definition.to-file.diff'], p['info'], 'bold'),
     t('Markdown strikethrough', ['markup.strikethrough'], p['dim'], 'strikethrough'),
     t('Invalid', ['invalid', 'invalid.illegal'], p['err'], 'underline'),
     t('Deprecated', ['invalid.deprecated'], p['warn'], 'strikethrough'),
    ]

def semantic(p):
    return {
     'namespace': p['ty'], 'class': p['ty'], 'interface': p['ty'], 'enum': p['ty'], 'struct': p['ty'], 'type': p['ty'], 'typeParameter': p['ty'],
     'function': p['fn'], 'method': p['fn'], 'macro': p['fn'], 'decorator': {'foreground': p['ty'], 'italic': True},
     'property': p['prop'], 'enumMember': p['num'], 'variable': p['ink'], 'parameter': p['ink'],
     'variable.readonly': p['num'], 'variable.defaultLibrary': p['num'], 'keyword': p['kw'], 'string': p['str'], 'number': p['num'], 'regexp': p['prop'],
     'comment': {'foreground': p['cm'], 'italic': True}, '*.deprecated': {'strikethrough': True},
    }

for key, p in PAL.items():
    theme = {'$schema': 'vscode://schemas/color-theme', 'name': p['name'], 'type': p['type'],
             'semanticHighlighting': True, 'colors': colors(p), 'tokenColors': tokens(p), 'semanticTokenColors': semantic(p)}
    with open(os.path.join(OUT, f'halflight-{key}-color-theme.json'), 'w') as f:
        json.dump(theme, f, indent=2)
    print(key, len(theme['colors']), 'workbench colours,', len(theme['tokenColors']), 'token rules')
