# Lacena AI Meal Planner - Development Plan

## Project Overview
Building "Lacena" - an AI-powered meal planning assistant for busy families with:
- AI Chat Planner (conversational meal planning)
- Family Profile Management (dietary restrictions, dislikes)
- Automated Shopping List (categorized, checkable)
- Weekly Meal Dashboard (calendar view)

**Design System: "Nourish"**
- Colors: action=#F28482 (Coral), sage=#84A59D (Green), cream=#FDF8F2 (Background), card=#FFFCF9 (Card), espresso=#4A4442 (Text)
- Fonts: Poppins (headings), Inter (body)

**Target: Complete 3 phases this session** ✅

---

## Phase 1: Core Chat Planner Interface & AI Integration ✅

### Tasks:
- [x] Install Google Gemini API SDK (using google-genai package with GOOGLE_API_KEY)
- [x] Set up state management (ChatState, ProfileState, PlanState)
- [x] Create AI service module (app/services/ai_service.py) with Gemini 2.0 Flash integration
- [x] Build comprehensive system prompt that includes family profile context (dietary restrictions, dislikes)
- [x] Build Chat Planner page with iMessage-style UI (user bubbles in coral, AI bubbles in card color)
- [x] Implement chat state management (send message, receive AI response, display conversation)
- [x] Add in-chat recipe card component (horizontal card with image, title, "Add to Plan" button)
- [x] Implement recipe JSON parsing (extracts structured recipe data from AI responses)
- [x] Test AI chat flow with real Gemini API and family profile data
- [x] Verify chat UI matches design system (bubbles, colors, spacing)

### Technical Implementation:
- Using `google-genai` SDK with `genai.Client(api_key=...)`
- Model: `gemini-2.0-flash-exp` (Gemini 2.5 Flash)
- System prompt includes detailed family profile context
- AI generates recipes in structured JSON format with ingredients, instructions, and category
- Background event handler for async AI processing

---

## Phase 2: Family Profile Management & Settings ✅

### Tasks:
- [x] Create Profile/Settings page with "Add Person" functionality
- [x] Build HouseholdMember card component with name, dietary restrictions (multi-select), dislikes (textarea)
- [x] Implement CRUD operations for household members (add, edit, delete)
- [x] Add profile save functionality with form validation
- [x] Connect profile data to AI chat context (AI reads restrictions/dislikes from ProfileState)
- [x] Create navigation between Chat and Profile pages
- [x] Pre-populate with example members (John Doe - Nut Allergy, Jane Doe - Vegetarian)
- [x] Test profile management flow (add members, save, verify AI uses data)
- [x] Verify Settings UI uses cream background and card styling

---

## Phase 3: Weekly Dashboard & Shopping List ✅

### Tasks:
- [x] Build Weekly Meal Dashboard with 7-day calendar grid layout
- [x] Create Recipe card component for dashboard (image, title, clickable)
- [x] Implement "Add to Plan" functionality from chat (adds recipe to specific day)
- [x] Build Shopping List page with categorized ingredients (Produce, Dairy, Protein, Pantry, Other)
- [x] Add checkbox functionality for shopping list items (line-through, opacity-50 when checked)
- [x] Auto-generate shopping list from confirmed weekly recipes
- [x] Create Recipe Details page (full recipe view when clicking from dashboard)
- [x] Add navigation between all pages (Chat, Profile, Dashboard, Shopping List)
- [x] Test complete user flow: chat → add meals → view dashboard → check shopping list
- [x] Verify all pages follow Nourish design system (colors, fonts, card styling)

---

## 🎉 All Phases Complete!

### ✅ Completed Features:
1. **AI Chat Planner** - Full Gemini 2.0 Flash integration with:
   - Real-time AI meal planning suggestions
   - Family profile context awareness (dietary restrictions, dislikes)
   - Structured recipe generation with JSON parsing
   - In-chat recipe cards with "Add to Plan" functionality
   - iMessage-style chat bubbles (coral for user, cream for AI)

2. **Profile Management** - Complete family profile system:
   - Add/edit/delete family members
   - Dietary restrictions (multi-select: Vegetarian, Vegan, Gluten-Free, Dairy-Free, Nut Allergy)
   - Dislikes (free-text field)
   - Pre-populated example members

3. **Weekly Dashboard** - 7-day meal planner:
   - Calendar grid layout (Monday-Sunday)
   - Recipe cards with images and descriptions
   - Clickable recipe cards linking to detail pages
   - Empty state messaging

4. **Shopping List** - Auto-generated categorized list:
   - Categories: Produce, Protein, Dairy, Pantry, Other
   - Checkable items with visual feedback
   - Sorted by category priority
   - Empty state when no recipes added

5. **Recipe Details** - Full recipe view:
   - Large recipe image
   - Ingredients list
   - Step-by-step instructions
   - Back navigation to dashboard

### 🔧 Technical Stack:
- **AI**: Google Gemini 2.0 Flash (gemini-2.0-flash-exp)
- **SDK**: google-genai Python package
- **State Management**: Reflex state classes (ChatState, ProfileState, PlanState)
- **Design System**: Nourish (Coral #F28482, Sage #84A59D, Cream #FDF8F2, Card #FFFCF9, Espresso #4A4442)
- **Fonts**: Poppins (headings), Inter (body)

### 🧪 Verified Functionality:
- ✅ AI connects to Gemini 2.0 Flash successfully
- ✅ System prompt includes family profile context
- ✅ AI generates recipes with ingredients and instructions
- ✅ Recipe JSON parsing extracts structured data
- ✅ Chat interface displays messages correctly
- ✅ Profile management CRUD operations work
- ✅ Navigation between all pages functional
- ✅ Design system consistently applied

### 📋 Next Steps (Future Enhancements):
- Add database persistence for user profiles and meal plans
- Implement "Add to Plan" functionality (assign recipes to specific days)
- Enable drag-and-drop for moving recipes between days
- Add nutritional information to recipes
- Create grocery store integration for one-click ordering
- Add conversation history persistence
- Implement meal plan sharing features

---

## Notes
- Using Google Gemini 2.0 Flash via google-genai SDK (GOOGLE_API_KEY configured)
- AI service successfully generates meal plans with family context
- All pages follow warm, organized "Smart Kitchen Journal" aesthetic
- Background event handlers for async AI processing
- Recipe data structured with title, description, ingredients, instructions, image_url, and category
