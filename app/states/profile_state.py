import reflex as rx
import uuid
from typing import TypedDict, Literal


class HouseholdMember(TypedDict):
    id: str
    name: str
    restrictions: list[str]
    dislikes: str


INITIAL_MEMBERS = [
    {
        "id": str(uuid.uuid4()),
        "name": "John Doe",
        "restrictions": ["Nut Allergy"],
        "dislikes": "Mushrooms, Cilantro",
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Jane Doe",
        "restrictions": ["Vegetarian"],
        "dislikes": "Spicy food",
    },
]


class ProfileState(rx.State):
    members: list[HouseholdMember] = []
    editing_member: HouseholdMember = {
        "id": "",
        "name": "",
        "restrictions": [],
        "dislikes": "",
    }
    is_editing: bool = False

    @rx.event
    def load_members(self):
        if not self.members:
            self.members = INITIAL_MEMBERS

    @rx.event
    def start_editing(self, member: HouseholdMember):
        self.is_editing = True
        self.editing_member = member

    @rx.event
    def reset_form(self):
        self.is_editing = False
        self.editing_member = {"id": "", "name": "", "restrictions": [], "dislikes": ""}

    @rx.event
    def toggle_restriction(self, restriction: str, checked: bool):
        if checked:
            if restriction not in self.editing_member["restrictions"]:
                self.editing_member["restrictions"].append(restriction)
        elif restriction in self.editing_member["restrictions"]:
            self.editing_member["restrictions"].remove(restriction)

    @rx.event
    def save_member(self, form_data: dict):
        name = form_data.get("name")
        dislikes = form_data.get("dislikes", "")
        if not name:
            return
        member_data = {
            "id": self.editing_member["id"] or str(uuid.uuid4()),
            "name": name,
            "restrictions": self.editing_member["restrictions"],
            "dislikes": dislikes,
        }
        if self.is_editing:
            self.members = [
                member_data if m["id"] == member_data["id"] else m for m in self.members
            ]
        else:
            self.members.append(member_data)
        self.reset_form()
        return rx.radix.primitives.dialog.close()

    @rx.event
    def delete_member(self, member_id: str):
        self.members = [m for m in self.members if m["id"] != member_id]