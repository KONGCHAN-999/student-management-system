/* App-wide UX helpers. Loaded last in base.html, after each page's own scripts. */
(function ($) {
  'use strict';

  /* 1. Highlight the menu item for the current page and open its group. */
  function markActiveNav() {
    var path = window.location.pathname;
    var best = null, bestLen = 0;
    $('.nav-sidebar a.nav-link[href]').each(function () {
      var href = this.getAttribute('href');
      if (!href || href === '#') return;
      var prefixes = [this.pathname].concat(($(this).data('match') || '').split(',').filter(Boolean));
      for (var i = 0; i < prefixes.length; i++) {
        var p = prefixes[i];
        if (path === p || (p.length > 1 && path.indexOf(p) === 0)) {
          if (p.length > bestLen) { best = this; bestLen = p.length; }
        }
      }
    });
    if (!best) return;
    var $a = $(best).addClass('active');
    var $tree = $a.closest('.nav-treeview');
    if ($tree.length) {
      $tree.show().closest('.has-treeview').addClass('menu-open')
        .children('.nav-link').addClass('active-parent');
    }
  }

  /* 2. Long, simple tables get search, sort and paging. */
  function isSimpleTable($t) {
    if ($t.closest('form').length) return false;                 // formsets, edit grids
    if ($t.is('.no-datatable, .table-sm') || $t.data('datatable') === false) return false;
    if ($.fn.dataTable.isDataTable($t[0])) return false;
    var $head = $t.find('thead tr');
    if ($head.length !== 1) return false;
    if ($t.find('[colspan], [rowspan]').length) return false;
    var cols = $head.children('th, td').length;
    var ok = true, rows = 0;
    $t.find('tbody tr').each(function () {
      rows++;
      if ($(this).children('td, th').length !== cols) { ok = false; return false; }
    });
    return ok && rows >= 8;
  }

  function enhanceTables() {
    if (!$.fn.dataTable) return;
    $.fn.dataTable.ext.errMode = 'none';
    $('.content table.table').each(function () {
      var $t = $(this);
      if (!isSimpleTable($t)) return;
      var $parent = $t.parent('.table-responsive');
      if ($parent.length) $t.unwrap();
      // Columns named "manage"/"actions" should not sort
      var noSort = [];
      $t.find('thead th').each(function (i) {
        var txt = $.trim($(this).text());
        if (/ຈັດການ|Action|ແກ້ໄຂ|ລົບ/.test(txt) || txt === '') noSort.push(i);
      });
      try {
        $t.DataTable({ columnDefs: [{ orderable: false, targets: noSort }] });
      } catch (e) { /* leave the plain table in place */ }
    });
  }

  /* 3. Friendly empty state for tables with no rows. */
  function emptyStates() {
    $('.content table.table').each(function () {
      var $t = $(this), $body = $t.children('tbody');
      if ($.fn.dataTable && $.fn.dataTable.isDataTable(this)) return;
      if (!$body.length || $body.children('tr').length) return;
      var cols = $t.find('thead tr:first').children().length || 1;
      $body.append('<tr><td class="table-empty" colspan="' + cols + '"><i class="bx bx-folder-open"></i>ຍັງບໍ່ມີຂໍ້ມູນ</td></tr>');
    });
  }

  /* 4. Required fields get a star; long forms get two columns on desktop. */
  function enhanceForms() {
    $('.content form').find('input[required], select[required], textarea[required]').each(function () {
      if (this.id) $('label[for="' + this.id + '"]').addClass('required');
    });
    $('.content form').each(function () {
      var $f = $(this);
      if ($f.find('table').length) return;
      if ($f.children('.form-group').length >= 8) {
        $f.addClass('form-grid').closest('.container').addClass('form-wide');
        $f.children('.form-group').has('textarea, input[type="file"]').addClass('span-2');
      }
    });
  }

  /* 5. Delete links open a confirmation popup instead of a separate page.
        The form posts to the same URL the delete page would have used. */
  function itemName($link) {
    var explicit = $link.data('name');
    if (explicit) return String(explicit);
    var $row = $link.closest('tr');
    if ($row.length) {
      var cells = $row.children('td').filter(function () {
        var t = $.trim($(this).text());
        return t && !/^\d+$/.test(t) && !$(this).find('a, button').length;
      });
      return $.trim(cells.slice(0, 2).map(function () { return $.trim($(this).text()); }).get().join(' · '));
    }
    var title = $.trim($('.content .card-body h5:first').text() || '');
    return title;
  }

  $(document).on('click', 'a[href*="/delete/"]:not([data-no-popup])', function (e) {
    if (e.ctrlKey || e.metaKey || e.shiftKey || e.which === 2) return;   // allow open-in-new-tab
    var $modal = $('#confirmDeleteModal');
    if (!$modal.length || !$.fn.modal) return;                          // fall back to the delete page
    e.preventDefault();
    var name = itemName($(this));
    $('#confirmDeleteForm').attr('action', this.getAttribute('href'));
    var $what = $('#confirmDeleteWhat').empty();
    if (name) $what.append(document.createTextNode('ທ່ານກຳລັງຈະລົບ '), $('<strong>').text('"' + name + '"'), '.<br>');
    $modal.modal('show');
  });
  $('#confirmDeleteModal').on('shown.bs.modal', function () {
    $(this).find('[data-dismiss="modal"]').trigger('focus');            // safe default: Cancel
  });

  /* 6. Stop double submits: disable the button and show progress. */
  $(document).on('submit', 'form', function (e) {
    if (e.isDefaultPrevented()) return;            // AJAX forms handle themselves
    var $f = $(this);
    if ($f.attr('method') && $f.attr('method').toLowerCase() === 'get') return;
    var $btn = $f.find('button[type="submit"], input[type="submit"]').not('.no-busy');
    setTimeout(function () {
      $btn.prop('disabled', true).each(function () {
        if (this.tagName === 'BUTTON') {
          $(this).data('label', $(this).html())
            .html('<span class="spinner-border spinner-border-sm mr-1" role="status"></span>' + $(this).text());
        }
      });
    }, 0);
  });
  // Re-enable buttons if the page is restored from the back/forward cache
  $(window).on('pageshow', function () {
    $('button[type="submit"], input[type="submit"]').prop('disabled', false).each(function () {
      var l = $(this).data('label'); if (l) $(this).html(l);
    });
  });

  $(function () {
    markActiveNav();
    enhanceTables();
    emptyStates();
    enhanceForms();
    $('[data-toggle="tooltip"]').tooltip();
  });
})(jQuery);
