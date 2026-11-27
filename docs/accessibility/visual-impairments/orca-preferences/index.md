---
myst:
  html_meta:
    description: Reference for Orca preferences that customize screen reader behavior in all applications, such as key echo, speech, Braille and voices.
---

```{tags}
Reference,
Desktop,
Accessibility
```

(orca-preferences)=
# Screen reader preferences

Orca preferences allow you to customize functionality in Orca which applies to all applications. An example of an Orca preference is key echo because key echo is something that applies to all applications.

Orca preferences can be configured globally or on the application level. Application-level preferences allow you to customize Orca functionality that only applies in certain environments, such as on web pages or in chat applications. As a result, you will only find these options available in the application-specific preferences dialogs and only for those applications to which these options apply. 

## Keyboard shortcuts to open preferences dialogs

::::{tab-set}
:::{tab-item} Laptop layout
:sync: orca-laptop

{kbd}`CapsLock+Space`
: Open Orca's Preferences

{kbd}`Ctrl+CapsLock+Space`
: Open Orca's Preferences for the current application
:::

:::{tab-item} Desktop layout
:sync: orca-desktop

{kbd}`Insert+Space`
: Open Orca's Preferences

{kbd}`Ctrl+Insert+Space`
: Open Orca's Preferences for the current application
:::
::::




## General preferences and profiles

The main Orca settings, and profile saving for switching between preferences.

:::{toctree}
:hidden:
:titlesonly:
:caption: Reference

orca-preferences-general
orca-preferences-profile
orca-preferences-key-binding
orca-preferences-voice
orca-preferences-speech
orca-preferences-key-echo
orca-preferences-braille
orca-preferences-text-attributes
orca-preferences-table-navigation
orca-preferences-spellcheck
orca-preferences-chat
:::

* {doc}`orca-preferences-general`
* {doc}`orca-preferences-profile`


## Key bindings

Orca's keyboard shortcuts.

* {doc}`orca-preferences-key-binding`


## Voice and speech

Configure the voice used by Orca, what gets spoken, and what gets spoken as you type.
 
* {doc}`orca-preferences-voice`
* {ref}`orca-speech-preferences`
* {doc}`orca-preferences-key-echo`


See also {ref}`add-dictionary-entries`.

## Braille 

Configure Orca's braille display support.
 
* {doc}`orca-preferences-braille`


## Text and documents processing

Control how Orca presents text attributes, navigates tables and reports spell-checking results.

* {doc}`orca-preferences-text-attributes`
* {doc}`orca-preferences-table-navigation`
* {doc}`orca-preferences-spellcheck`



## Chat clients

Configure how Orca behaves when providing access to instant messaging and internet relay chat clients. 

* {doc}`orca-preferences-chat`
