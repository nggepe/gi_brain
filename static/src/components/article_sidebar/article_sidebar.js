/** @odoo-module **/

import { Component, xml } from "@odoo/owl";

export class ArticleSidebar extends Component {
    static template = xml`
        <div class="article_sidebar">
            <ul class="list-group">
                <li class="list-group-item"><a href="#">Home</a></li>
                <li class="list-group-item"><a href="#">Settings</a></li>
                <li class="list-group-item"><a href="#">Profile</a></li>
            </ul>
        </div>
    `;
}
