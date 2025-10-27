/** @odoo-module **/

import { Component, xml } from "@odoo/owl";
import { SideBarItems } from "./sidebar_items";

export class ArticleSidebar extends Component {
  static template = xml`
        <div class="article_sidebar">
            <ul class="list-group">
                <SideBarItems />
            </ul>
        </div>
    `;
  static components = { SideBarItems };
}
