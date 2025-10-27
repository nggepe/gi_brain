/** @odoo-module **/

import { Component, xml } from "@odoo/owl";

export class SideBarItems extends Component {
  static template = xml`
    <t>
        <li class="list-group-item"><a href="#">Home</a></li>
        <li class="list-group-item"><a href="#">Settings</a></li>
        <li class="list-group-item"><a href="#">Profile</a></li>
    </t>
    `;
}
