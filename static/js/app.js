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

  /* 4. Forms: required stars, two columns for long forms, and the small
        helpers several forms share (age from date of birth, phone prefix). */
  function enhanceForms($root) {
    $root = $root || $('.content');
    $root.find('form').find('input[required], select[required], textarea[required]').each(function () {
      if (this.id) $root.find('label[for="' + this.id + '"]').addClass('required');
    });
    $root.find('form').each(function () {
      var $f = $(this);
      if ($f.find('table').length) return;
      if ($f.children('.form-group').length >= 8) {
        $f.addClass('form-grid').closest('.container').addClass('form-wide');
        $f.children('.form-group').has('textarea, input[type="file"]').addClass('span-2');
      }
    });
    formHelpers($root);
  }

  function ageFrom(value) {
    var dob = new Date(value);
    if (isNaN(dob)) return '';
    var now = new Date(), age = now.getFullYear() - dob.getFullYear();
    var m = now.getMonth() - dob.getMonth();
    if (m < 0 || (m === 0 && now.getDate() < dob.getDate())) age--;
    return age >= 0 ? age : '';
  }

  function formHelpers($root) {
    var $dob = $root.find('#id_date_of_birth');
    if ($dob.length) {
      $dob.attr('max', new Date().toISOString().slice(0, 10));
      var $age = $root.find('#id_age');
      $dob.off('change.age').on('change.age', function () { if ($age.length) $age.val(ageFrom(this.value)); });
    }
    var $tel = $root.find('#id_tel');
    if ($tel.length && !$.trim($tel.val())) $tel.val('+856 20 ');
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

  function confirmDelete(href, name) {
    $('#confirmDeleteForm').attr('action', href);
    var $what = $('#confirmDeleteWhat').empty();
    if (name) $what.append(document.createTextNode('ທ່ານກຳລັງຈະລົບ '), $('<strong>').text('"' + name + '"'), '.<br>');
    $('#confirmDeleteModal').modal('show');
  }

  $(document).on('click', 'a[href*="/delete/"]:not([data-no-popup])', function (e) {
    if (e.ctrlKey || e.metaKey || e.shiftKey || e.which === 2) return;   // allow open-in-new-tab
    if (!$('#confirmDeleteModal').length || !$.fn.modal) return;        // fall back to the delete page
    e.preventDefault();
    confirmDelete(this.getAttribute('href'), itemName($(this)));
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

  /* 7. Popup pages: links and rows with data-modal load the add / edit /
        detail page into #pageModal. Forms submit from inside the popup:
        a redirect means saved, so the current page reloads and shows the
        toast; any other answer (validation errors) is shown in the popup. */
  var $pm = $('#pageModal'), $pmBody = $('#pageModalBody'), $pmTitle = $('#pageModalTitle'),
      $pmActions = $pm.find('.modal-header-actions'), pmUrl = null;

  function pmLoading() {
    $pmBody.html('<div class="pm-loading"><span class="spinner-border text-primary"></span></div>');
  }

  function pmError(msg) {
    $pmBody.prepend($('<div class="alert alert-danger"></div>').text(msg));
  }

  function pmRender(html, url) {
    var $doc = $('<div>').append($.parseHTML(html, document, false));   // scripts are not run
    if ($doc.find('#login-form').length) { window.location = url; return; }   // session ended
    var $content = $doc.find('.content > .container-fluid').first();
    if (!$content.length) { window.location = url; return; }

    // Title: the page heading without its back button
    var $title = $doc.find('.page-title').first().clone();
    $title.find('.btn-back').remove();
    var title = $.trim($title.text());
    var $cardHeader = $content.find('.card-header').first();
    if (!title && $cardHeader.length) {
      var $t = $cardHeader.find('.title-text, .card-title').first();
      title = $.trim($t.text());
    }
    $pmTitle.text(title);

    // Header buttons (edit / delete on detail pages) move to the popup header
    $pmActions.empty();
    if ($cardHeader.length) {
      $cardHeader.find('.card-tools').children('a, button').appendTo($pmActions);
      $cardHeader.remove();
    }
    $content.find('.btn-back').remove();
    $content.find('.title-row').each(function () { if (!$.trim($(this).text())) $(this).remove(); });

    $pmBody.empty().append($content.children());
    var big = $pmBody.find('form').children('.form-group').length >= 8 || $pmBody.find('.form-group.border-bottom.row').length;
    $pm.find('.modal-dialog').toggleClass('modal-xl', !!big).toggleClass('modal-lg', !big);
    pmUrl = url;
    enhanceForms($pmBody);
    $pmBody.find('input:visible, select:visible, textarea:visible').not('[readonly]').first().trigger('focus');
  }

  function pmOpen(url) {
    $pmTitle.text(''); $pmActions.empty(); pmLoading();
    if (!$pm.hasClass('show')) $pm.modal('show');
    $.ajax({ url: url, dataType: 'html' })
      .done(function (html) { pmRender(html, url); })
      .fail(function () { window.location = url; });       // fall back to the full page
  }

  $(document).on('click', 'a[data-modal]', function (e) {
    if (e.ctrlKey || e.metaKey || e.shiftKey || e.which === 2 || !$pm.length) return;
    e.preventDefault();
    pmOpen(this.getAttribute('href'));
  });
  $(document).on('click', 'tr[data-modal]', function (e) {
    if ($(e.target).closest('a, button, input, select, form').length) return;
    if (e.ctrlKey || e.metaKey || e.shiftKey || !$pm.length) return;
    var href = $(this).data('href');
    if (href) pmOpen(href);
  });

  // Delete from inside the popup: close it first, then ask for confirmation
  $pm.on('click', 'a[href*="/delete/"]', function (e) {
    if (e.ctrlKey || e.metaKey || e.shiftKey || e.which === 2) return;
    e.preventDefault(); e.stopPropagation();
    var href = this.getAttribute('href');
    var name = $(this).data('name') || $.trim($pmBody.find('h5:first').text()) || $pmTitle.text();
    $pm.one('hidden.bs.modal', function () { confirmDelete(href, name); });
    $pm.modal('hide');
  });

  $pmBody.on('submit', 'form', function (e) {
    var form = this, method = (form.getAttribute('method') || 'get').toLowerCase();
    if (method !== 'post') return;
    e.preventDefault();
    var $btn = $(form).find('button[type="submit"], input[type="submit"]');
    var label = $btn.first().html();
    $btn.prop('disabled', true).filter('button').html('<span class="spinner-border spinner-border-sm mr-1"></span> ກຳລັງບັນທຶກ...');
    var action = form.getAttribute('action') || pmUrl;
    fetch(action, { method: 'POST', body: new FormData(form), credentials: 'same-origin', redirect: 'manual' })
      .then(function (res) {
        if (res.type === 'opaqueredirect' || (res.status >= 300 && res.status < 400)) {
          window.location.reload();                          // saved: reload shows the toast
          return null;
        }
        return res.text().then(function (html) {
          if (res.ok) { pmRender(html, pmUrl); return; }
          $btn.prop('disabled', false).first().html(label);
          pmError('ບັນທຶກບໍ່ສຳເລັດ (' + res.status + '). ກະລຸນາລອງໃໝ່.');
        });
      })
      .catch(function () {
        $btn.prop('disabled', false).first().html(label);
        pmError('ເຊື່ອມຕໍ່ບໍ່ໄດ້. ກະລຸນາລອງໃໝ່.');
      });
  });

  $pm.on('hidden.bs.modal', function () { $pmBody.empty(); $pmActions.empty(); pmUrl = null; });

  $(function () {
    markActiveNav();
    enhanceTables();
    emptyStates();
    enhanceForms();
    $('[data-toggle="tooltip"]').tooltip();
  });
})(jQuery);
