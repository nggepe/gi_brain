/** @odoo-module **/

import { patch } from "@web/core/utils/patch";
import { FormRenderer } from "@web/views/form/form_renderer";
import { onMounted, mount } from "@odoo/owl";
import { ArticleSidebar } from "../components/article_sidebar/article_sidebar";

patch(FormRenderer.prototype, {
  setup() {
    super.setup();
    onMounted(() => {
      const sidebarContainer = document.querySelector(
        ".article_sidebar_container"
      );
      if (sidebarContainer) {
        if (sidebarContainer.children.length === 0) {
          mount(ArticleSidebar, sidebarContainer, {
            props: {},
            parent: this,
          });
        }
      }
    });
  },
});
