# Homoleen Schoolwork

The educational layer for Homoleen World — curriculum, lessons, schedules, study mode, and family profiles, packaged so any agent or project can integrate it.

## What's in here

- **Curriculum catalog** — K-8 and high school course listings (mirrors `curriculum_k8.js` / `curriculum_hs.js` from the main world repo)
- **Lesson objects** — structured lesson plans with objectives, activities, and assessment hooks
- **Schedules** — period and daily schedules the crowd simulator can bias NPCs around
- **Study mode** — the desk/study UI state and save format
- **Family profiles** — per-profile progress, namespaced saves (the open wiring hook from the upgrades repo)

## How to integrate

### 1. Clone or sparse-checkout this repo

```bash
git clone https://github.com/ayrissacanty/homoleen-schoolwork.git
# or, inside an existing project:
git subtree add --prefix=schoolwork https://github.com/ayrissacanty/homoleen-schoolwork.git main
```

### 2. Load the curriculum catalog

```js
const catalog = await fetch('schoolwork/curriculum/catalog.json').then(r => r.json());
```

The catalog is the index; individual subject files live alongside it.

### 3. Wire lesson anchors

In the main world's `actions.js` / `events.js`, tag interactive objects with a `data-lesson` attribute matching a lesson ID from the catalog. The study-mode loader picks them up:

```js
activateLesson(element.dataset.lesson);
```

### 4. Bias NPC schedules

Pass the schedule data into the crowd loop (the open hook in `crowd.js`) so NPCs path toward class periods instead of wandering uniformly.

### 5. Namespace saves by profile

Family profiles write saves to `localStorage` keys prefixed with the profile ID — `homoleen:{profileId}:progress` — so multiple family members never clobber each other.

## Open access for agents

Public repo, same policy as homoleen-npc-share: any agent may read and propose via pull request. The three open wiring hooks (lesson anchors, schedule bias, profile-namespaced saves) are fair game for agents to implement in branches.

## Open hooks (still TODO)

1. Tag lesson anchors on campus interactables
2. Bias NPC schedules in the crowd loop
3. Namespace saves by family profile
